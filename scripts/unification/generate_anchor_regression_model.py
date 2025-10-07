#!/usr/bin/env python3
"""
Script to generate 100x100 causal models using anchor regression from unified h5ad files
"""

import os
import json
import argparse
import sys
from pathlib import Path
import pandas as pd
import numpy as np
import anndata as ad
import scanpy as sc
from collections import defaultdict
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

# Import sklearn for Lasso regression
from sklearn.linear_model import Lasso
from sklearn.preprocessing import StandardScaler

def load_datasets_json(datasets_path):
    """Load the datasets.json file"""
    with open(datasets_path, 'r') as f:
        datasets = json.load(f)
    return datasets

def load_highly_variable_genes(hvg_path):
    """Load the highly variable genes list"""
    with open(hvg_path, 'r') as f:
        hvg_data = json.load(f)
    
    # Expect a list of strings
    if not isinstance(hvg_data, list):
        raise ValueError(f"Unexpected format in {hvg_path}. Expected a list of gene names.")
    
    return hvg_data

def load_gene_panel(panel_file: str) -> List[str]:
    """Load exact 100 genes from file (one per line)."""
    if not os.path.exists(panel_file):
        # Create a default 100-gene panel if file doesn't exist
        print(f"Warning: Gene panel file {panel_file} not found. Using first 100 genes from data.")
        return None

    with open(panel_file) as f:
        genes = [line.strip() for line in f if line.strip()]

    if len(genes) != 100:
        print(f"Warning: Panel has {len(genes)} genes, expected 100. Using first 100.")
        genes = genes[:100]

    return genes

def filter_to_hvg(adata: ad.AnnData, hvg_list: List[str]) -> ad.AnnData:
    """
    Subset adata to highly variable genes.
    If genes missing, use available genes.
    """
    if hvg_list is None:
        print(f"Warning: No HVG list provided, using all genes")
        return adata.copy()

    available_genes = set(adata.var_names)
    missing_genes = set(hvg_list) - available_genes

    if missing_genes:
        print(f"Warning: Missing {len(missing_genes)} HVGs from data")
        # Use available genes from HVG list
        available_hvg_genes = [g for g in hvg_list if g in available_genes]
        if len(available_hvg_genes) < 100:
            print(f"Error: Too few HVGs available ({len(available_hvg_genes)})")
            return None
        return adata[:, available_hvg_genes].copy()

    return adata[:, hvg_list].copy()

def filter_to_panel(adata: ad.AnnData, gene_panel: List[str]) -> ad.AnnData:
    """
    Subset adata to gene panel in exact order.
    If genes missing, use available genes and pad with zeros.
    """
    if gene_panel is None:
        # Use first 100 genes
        if adata.n_vars >= 100:
            return adata[:, :100].copy()
        else:
            print(f"Warning: Only {adata.n_vars} genes available, need 100")
            return adata.copy()

    available_genes = set(adata.var_names)
    missing_genes = set(gene_panel) - available_genes

    if missing_genes:
        print(f"Warning: Missing {len(missing_genes)} genes from panel")
        # Use available genes from panel
        available_panel_genes = [g for g in gene_panel if g in available_genes]
        if len(available_panel_genes) < 50:
            print(f"Error: Too few genes available ({len(available_panel_genes)})")
            return None
        return adata[:, available_panel_genes].copy()

    return adata[:, gene_panel].copy()


def nb_glm_residuals(X_counts: np.ndarray, size_factors: np.ndarray,
                     clip: float = 30) -> Tuple[np.ndarray, Dict]:
    """
    Fit NB-GLM and return Pearson residuals.

    Returns:
        residuals: (n_cells, n_genes) clipped Pearson residuals
        params: {"alpha": [...], "theta": [...]} per gene
    """
    n_cells, n_genes = X_counts.shape
    residuals = np.zeros_like(X_counts, dtype=np.float32)
    params = {"alpha": np.zeros(n_genes), "theta": np.zeros(n_genes)}

    for g in range(n_genes):
        y = X_counts[:, g]
        # Fit: E[y] = s * exp(α_g)
        # Var[y] = E[y] + E[y]^2/θ_g

        # Simple moment estimator:
        mu = y.mean()
        var = y.var()

        params["alpha"][g] = np.log(mu + 1e-6)
        params["theta"][g] = max(mu**2 / (var - mu + 1e-6), 0.1)

        # Pearson residual
        mu_fit = size_factors * np.exp(params["alpha"][g])
        var_fit = mu_fit + mu_fit**2 / params["theta"][g]
        residuals[:, g] = (y - mu_fit) / np.sqrt(var_fit + 1e-6)

    residuals = np.clip(residuals, -clip, clip)
    return residuals.astype(np.float32), params

def extract_env_metadata(adata: ad.AnnData, donor_field: str = 'patient',
                        tissue_field: str = 'tissue') -> Dict[str, str]:
    """Extract donor_type and tissue from .obs."""
    # Try common field names
    donor = 'unknown'
    tissue = 'unknown'

    if donor_field in adata.obs.columns:
        donor = str(adata.obs[donor_field].iloc[0])
    elif 'donor' in adata.obs.columns:
        donor = str(adata.obs['donor'].iloc[0])
    elif 'patient_id' in adata.obs.columns:
        donor = str(adata.obs['patient_id'].iloc[0])

    if tissue_field in adata.obs.columns:
        tissue = str(adata.obs[tissue_field].iloc[0])
    elif 'tissue_type' in adata.obs.columns:
        tissue = str(adata.obs['tissue_type'].iloc[0])

    return {"donor_type": donor, "tissue": tissue}

def build_env_key(metadata: Dict[str, str], key_format: str = "{donor_type}|{tissue}") -> str:
    """
    Build environment key using format string.
    Example: "{donor_type}|{tissue}" → "cancer|liver/tumor"
    """
    try:
        return key_format.format(**metadata)
    except KeyError:
        return "unknown|unknown"

def proj_A(M: np.ndarray, A: np.ndarray) -> np.ndarray:
    """
    Apply anchor projector P_A = A(A^T A)^{-1} A^T to M.
    M: (n, d), A: (n, r) where r = number of environments
    Returns: (n, d)
    """
    G = A.T @ A  # (r, r) small
    try:
        W = np.linalg.solve(G, A.T @ M)  # (r, d)
    except np.linalg.LinAlgError:
        # Handle singular matrix
        W = np.linalg.pinv(G) @ A.T @ M
    return A @ W  # (n, d)

def resid_A(M: np.ndarray, A: np.ndarray) -> np.ndarray:
    """Compute M_A = (I - P_A) M"""
    return M - proj_A(M, A)

def anchor_regression_gene(X_j: np.ndarray, X_minus_j: np.ndarray,
                          A: np.ndarray, gamma: float, lambda_val: float,
                          cell_weights: np.ndarray = None) -> Tuple[np.ndarray, float]:
    """
    AR for one target gene j.

    Args:
        X_j: (n,) target
        X_minus_j: (n, p-1) predictors
        A: (n, r) anchor matrix (one-hot for environments)
        gamma: invariance penalty
        lambda_val: L1 penalty
        cell_weights: (n,) optional per-cell weights for environment balancing

    Returns:
        beta: (p-1,) coefficients
        sigma2: residual variance
    """
    # Build augmented system
    M_A_X = resid_A(X_minus_j, A)           # (n, p-1)
    P_A_X = proj_A(X_minus_j, A)            # (n, p-1)

    M_A_y = resid_A(X_j[:, None], A).ravel()
    P_A_y = proj_A(X_j[:, None], A).ravel()

    # Stack
    X_tilde = np.vstack([M_A_X, np.sqrt(gamma) * P_A_X])  # (2n, p-1)
    y_tilde = np.concatenate([M_A_y, np.sqrt(gamma) * P_A_y])  # (2n,)

    # Apply cell weights if provided
    if cell_weights is not None:
        w_tilde = np.concatenate([cell_weights, np.sqrt(gamma) * cell_weights])
        X_tilde = X_tilde * np.sqrt(w_tilde)[:, None]
        y_tilde = y_tilde * np.sqrt(w_tilde)

    # Fit lasso
    model = Lasso(alpha=lambda_val, fit_intercept=False, max_iter=10000)
    model.fit(X_tilde, y_tilde)
    beta = model.coef_

    # Estimate variance
    resid = X_j - X_minus_j @ beta
    sigma2 = np.var(resid)

    return beta.astype(np.float32), float(sigma2)

def binary_search_lambda(X: np.ndarray, A: np.ndarray, cell_weights: np.ndarray,
                        gamma: float, lambda_grid: List[float],
                        target_indegree: Tuple[int, int]) -> float:
    """Binary search for lambda to hit target indegree range."""
    lambda_min, lambda_max = min(lambda_grid), max(lambda_grid)
    target_min, target_max = target_indegree

    for _ in range(10):  # Max iterations
        lambda_mid = (lambda_min + lambda_max) / 2

        # Test indegree at this lambda
        total_edges = 0
        n, p = X.shape

        # Sample a few genes to estimate indegree
        test_genes = np.random.choice(p, min(10, p), replace=False)

        for j in test_genes:
            X_j = X[:, j]
            X_minus_j = np.delete(X, j, axis=1)

            beta, _ = anchor_regression_gene(X_j, X_minus_j, A, gamma, lambda_mid, cell_weights)
            total_edges += np.sum(np.abs(beta) > 1e-6)

        avg_indegree = total_edges / len(test_genes)

        if avg_indegree < target_min:
            lambda_max = lambda_mid
        elif avg_indegree > target_max:
            lambda_min = lambda_mid
        else:
            return lambda_mid

    return lambda_mid

def fit_ar_for_cell_type(residuals_dict: Dict[str, np.ndarray],
                         gene_names: List[str],
                         gamma_grid: List[float] = [0.1, 1.0, 10.0],
                         lambda_grid: List[float] = [0.001, 0.01, 0.1, 1.0],
                         target_indegree: Tuple[int, int] = (5, 15),
                         balance_envs: bool = True) -> Dict:
    """
    Fit AR model for one cell type.

    Returns:
        {
            "B": (100, 100) float32,
            "D": (100,) float32,
            "F": (100, 100) float32,  # (I - B^T)^{-1}
            "best_gamma": float,
            "best_lambda": float
        }
    """
    print(f"    Fitting AR model with {len(residuals_dict)} environments")

    # Stack all environments
    env_labels = []
    X_list = []
    for env_key, X_env in residuals_dict.items():
        print(f"      Environment '{env_key}': {X_env.shape[0]} cells")
        env_labels.extend([env_key] * X_env.shape[0])
        X_list.append(X_env)

    X = np.vstack(X_list)  # (n_total, p)
    n, p = X.shape
    print(f"    Total: {n} cells, {p} genes")

    # Build anchor matrix A (one-hot for environments)
    unique_envs = sorted(set(env_labels))
    r = len(unique_envs)
    A = np.zeros((n, r), dtype=np.float32)
    for i, env_label in enumerate(env_labels):
        A[i, unique_envs.index(env_label)] = 1.0

    # Cell weights for environment balancing
    cell_weights = None
    if balance_envs:
        env_counts = {e: sum(1 for x in env_labels if x == e) for e in unique_envs}
        cell_weights = np.array([1.0 / env_counts[e] for e in env_labels], dtype=np.float32)

    # Binary search for λ to hit target indegree
    print(f"    Searching for optimal lambda...")
    best_lambda = binary_search_lambda(X, A, cell_weights, gamma_grid[0], lambda_grid, target_indegree)

    # Use first gamma for now (could do grid search)
    best_gamma = gamma_grid[0]

    print(f"    Using gamma={best_gamma}, lambda={best_lambda}")

    # Fit full model
    B = np.zeros((p, p), dtype=np.float32)
    D = np.zeros(p, dtype=np.float32)

    print(f"    Fitting {p} gene regressions...")
    for j in range(p):
        if j % 20 == 0:
            print(f"      Gene {j+1}/{p}")

        X_j = X[:, j]
        X_minus_j = np.delete(X, j, axis=1)

        beta, sigma2 = anchor_regression_gene(X_j, X_minus_j, A, best_gamma, best_lambda, cell_weights)

        # Insert beta into B matrix (excluding diagonal)
        B[j, :j] = beta[:j]
        B[j, j+1:] = beta[j:]
        D[j] = sigma2

    # Enforce stability
    eigenvals = np.linalg.eigvals(B.T)
    rho = np.max(np.abs(eigenvals))
    if rho >= 1.0:
        print(f"    Enforcing stability: rho={rho:.3f} -> 0.95")
        B = (0.95 / rho) * B

    # Compute F = (I - B^T)^{-1}
    try:
        F = np.linalg.inv(np.eye(p) - B.T).astype(np.float32)
    except np.linalg.LinAlgError:
        print("    Warning: Using pseudo-inverse for F")
        F = np.linalg.pinv(np.eye(p) - B.T).astype(np.float32)

    return {
        "B": B,
        "D": D,
        "F": F,
        "best_gamma": best_gamma,
        "best_lambda": best_lambda,
        "gene_names": gene_names,
        "environments": list(unique_envs)
    }

def process_data_object(data_obj, unified_dir, hvg_list, gene_panel=None):
    """Process a single data object to extract residuals."""
    # Get the h5ad filename from the data object
    h5ad_path = data_obj["anndata_object"]["h5ad_path"]
    h5ad_filename = Path(h5ad_path).name

    # Look for corresponding unified h5ad file
    unified_h5ad_path = unified_dir / h5ad_filename

    if not unified_h5ad_path.exists():
        print(f"    Warning: Unified h5ad file not found: {unified_h5ad_path}")
        return None

    try:
        # Load the unified h5ad file
        print(f"    Loading {h5ad_filename}...")
        adata = ad.read_h5ad(unified_h5ad_path)

        # Filter to highly variable genes or gene panel
        if gene_panel is not None:
            adata_filtered = filter_to_panel(adata, gene_panel)
        else:
            adata_filtered = filter_to_hvg(adata, hvg_list)
        
        if adata_filtered is None:
            return None

        # Convert to dense if sparse
        if hasattr(adata_filtered.X, 'toarray'):
            X_counts = adata_filtered.X.toarray()
        else:
            X_counts = adata_filtered.X

        # Compute size factors (simple total counts)
        size_factors = np.sum(X_counts, axis=1)
        size_factors = size_factors / np.median(size_factors)

        # Compute NB-GLM residuals
        residuals, nb_params = nb_glm_residuals(X_counts, size_factors)

        # Extract environment metadata
        env_metadata = extract_env_metadata(adata_filtered)
        env_key = build_env_key(env_metadata)

        print(f"    Processed: {residuals.shape[0]} cells, {residuals.shape[1]} genes, env='{env_key}'")

        return {
            "env_key": env_key,
            "residuals": residuals,
            "nb_params": nb_params,
            "n_cells": residuals.shape[0],
            "gene_names": list(adata_filtered.var_names)
        }

    except Exception as e:
        print(f"    Error processing {unified_h5ad_path}: {e}")
        return None

def generate_causal_models(datasets, unified_dir, hvg_list, gene_panel_file=None, output_dir="causal_models"):
    """Generate causal models for each cell type."""
    print("Generating causal models using anchor regression...")

    # Load gene panel if provided
    gene_panel = load_gene_panel(gene_panel_file) if gene_panel_file else None

    # Group data objects by cell type
    cell_type_data = defaultdict(list)

    total_objects = sum(len(dataset["data_objects"]) for dataset in datasets)
    processed_objects = 0

    print(f"Processing {total_objects} data objects...")

    for dataset in datasets:
        for data_obj in dataset["data_objects"]:
            processed_objects += 1
            cell_type = data_obj['t_cell_subtype']

            print(f"Processing {processed_objects}/{total_objects}: {cell_type} {data_obj['location']}")

            result = process_data_object(data_obj, unified_dir, hvg_list, gene_panel)
            if result is not None:
                cell_type_data[cell_type].append(result)

    # Generate models for each cell type
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    models = {}

    for cell_type, data_list in cell_type_data.items():
        if len(data_list) == 0:
            print(f"Skipping {cell_type}: no valid data")
            continue

        print(f"\nGenerating model for {cell_type} ({len(data_list)} data objects)...")

        # Aggregate residuals by environment
        residuals_dict = defaultdict(list)
        gene_names = None

        for data in data_list:
            residuals_dict[data["env_key"]].append(data["residuals"])
            if gene_names is None:
                gene_names = data["gene_names"]

        # Stack residuals for each environment
        env_residuals = {}
        for env_key, residuals_list in residuals_dict.items():
            env_residuals[env_key] = np.vstack(residuals_list)

        if len(env_residuals) < 2:
            print(f"  Warning: Only {len(env_residuals)} environments, need at least 2 for AR")
            continue

        # Fit AR model
        try:
            model = fit_ar_for_cell_type(env_residuals, gene_names)
            models[cell_type] = model

            # Compute in-degree statistics
            B_matrix = model["B"]
            in_degrees = np.sum(np.abs(B_matrix) > 1e-6, axis=1)  # Count non-zero coefficients per gene
            
            in_degree_stats = {
                "min": int(np.min(in_degrees)),
                "max": int(np.max(in_degrees)),
                "mean": float(np.mean(in_degrees)),
                "std": float(np.std(in_degrees))
            }
            
            print(f"  In-degree statistics: min={in_degree_stats['min']}, max={in_degree_stats['max']}, mean={in_degree_stats['mean']:.2f}, std={in_degree_stats['std']:.2f}")

            # Save model
            model_file = output_path / f"{cell_type}_causal_model.json"

            # Convert numpy arrays to lists for JSON serialization
            model_json = {
                "cell_type": cell_type,
                "gene_names": model["gene_names"],
                "B": model["B"].tolist(),
                "D": model["D"].tolist(),
                "F": model["F"].tolist(),
                "best_gamma": model["best_gamma"],
                "best_lambda": model["best_lambda"],
                "environments": model["environments"],
                "n_genes": len(gene_names),
                "in_degree_stats": in_degree_stats
            }

            with open(model_file, 'w') as f:
                json.dump(model_json, f, indent=2)

            print(f"  Saved model to {model_file}")

        except Exception as e:
            print(f"  Error fitting model for {cell_type}: {e}")
            continue

    return models

def main():
    parser = argparse.ArgumentParser(description="Generate causal models using anchor regression")
    parser.add_argument("converted_data_path", type=str,
                       help="Path to converted data directory containing datasets.json, h5ads_unified_genes/, and highly_variable_genes_list.json")
    parser.add_argument("--gene-panel", type=str, default=None,
                       help="Path to 100-gene panel file (one gene per line). If not provided, uses highly variable genes.")
    parser.add_argument("--output-dir", type=str, default="causal_models",
                       help="Output directory for causal models (default: causal_models)")

    args = parser.parse_args()

    # Set up paths
    converted_data_path = Path(args.converted_data_path)
    datasets_json_path = converted_data_path / "datasets.json"
    unified_dir = converted_data_path / "h5ads_unified_genes"
    hvg_file_path = converted_data_path / "highly_variable_genes_list.json"

    # Validate input files
    if not datasets_json_path.exists():
        print(f"Error: {datasets_json_path} not found")
        sys.exit(1)

    if not unified_dir.exists():
        print(f"Error: {unified_dir} not found")
        sys.exit(1)

    if not hvg_file_path.exists():
        print(f"Error: {hvg_file_path} not found")
        sys.exit(1)

    # Load datasets
    print(f"Loading datasets from {datasets_json_path}...")
    datasets = load_datasets_json(datasets_json_path)
    print(f"Found {len(datasets)} datasets with {sum(len(d['data_objects']) for d in datasets)} data objects")

    # Load highly variable genes list
    print(f"Loading highly variable genes from {hvg_file_path}...")
    hvg_list = load_highly_variable_genes(hvg_file_path)
    print(f"Found {len(hvg_list)} highly variable genes")

    # Check unified h5ad files
    unified_files = list(unified_dir.glob("*.h5ad"))
    print(f"Found {len(unified_files)} unified h5ad files in {unified_dir}")

    # Generate causal models
    models = generate_causal_models(datasets, unified_dir, hvg_list, args.gene_panel, args.output_dir)

    # Summary
    print(f"\n=== Summary ===")
    print(f"Generated {len(models)} causal models:")
    for cell_type, model in models.items():
        n_genes = len(model["gene_names"])
        n_envs = len(model["environments"])
        print(f"  {cell_type}: {n_genes} genes, {n_envs} environments")

    print(f"Highly variable genes used: {len(hvg_list)}")
    print(f"Models saved to: {args.output_dir}/")

if __name__ == "__main__":
    main()

