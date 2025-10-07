#!/usr/bin/env python3
"""
Script to generate causal models using Invariant Causal Prediction (ICP) 
for CD4 and CD8 T cells based on highly variable genes
"""

import argparse
import sys
import json
from pathlib import Path
import pandas as pd
import anndata as ad
import numpy as np
import causalicp as icp
from sklearn.utils import resample
import rpy2.robjects as ro
from rpy2.robjects import pandas2ri, numpy2ri
from rpy2.robjects.packages import importr

def load_datasets_json(datasets_path):
    """Load the datasets.json file"""
    with open(datasets_path, 'r') as f:
        datasets = json.load(f)
    return datasets

def load_highly_variable_genes(hvg_path):
    """Load highly variable genes from JSON file"""
    with open(hvg_path, 'r') as f:
        hvg_data = json.load(f)
    
    if isinstance(hvg_data, list):
        # Simple list format
        return hvg_data
    elif isinstance(hvg_data, dict) and 'highly_variable_genes' in hvg_data:
        # Full format with metadata
        return hvg_data['highly_variable_genes']
    else:
        raise ValueError("Invalid highly variable genes file format")

def subsample_anndata(adata, max_cells=1000):
    """Subsample an AnnData object to reduce computational load"""
    if adata.n_obs <= max_cells:
        return adata
    
    print(f"    Subsampling from {adata.n_obs} to {max_cells} cells")
    cell_indices = resample(range(adata.n_obs), n_samples=max_cells, random_state=42, replace=False)
    return adata[cell_indices, :].copy()

def load_cell_type_data(datasets, unified_dir, cell_type, hvg_list, max_cells_per_dataset=1000):
    """Load and combine data for a specific cell type (CD4 or CD8)"""
    print(f"\nLoading {cell_type} data...")
    
    cell_type_data = []
    dataset_labels = []
    
    for dataset in datasets:
        for data_obj in dataset["data_objects"]:
            if data_obj["t_cell_subtype"].upper() == cell_type.upper():
                # Get the h5ad filename
                h5ad_path = data_obj["anndata_object"]["h5ad_path"]
                h5ad_filename = Path(h5ad_path).name
                unified_h5ad_path = unified_dir / h5ad_filename
                
                if not unified_h5ad_path.exists():
                    print(f"    Warning: {unified_h5ad_path} not found, skipping")
                    continue
                
                print(f"    Loading {h5ad_filename}...")
                adata = ad.read_h5ad(unified_h5ad_path)
                
                # Subsample to reduce computational load
                adata = subsample_anndata(adata, max_cells_per_dataset)
                
                # Filter to highly variable genes
                hvg_mask = adata.var.index.isin(hvg_list)
                adata_hvg = adata[:, hvg_mask].copy()
                
                print(f"      {adata_hvg.n_obs} cells × {adata_hvg.n_vars} HVGs")
                
                # Convert to dense array and add to list
                if hasattr(adata_hvg.X, 'toarray'):
                    expression_data = adata_hvg.X.toarray()
                else:
                    expression_data = adata_hvg.X
                
                cell_type_data.append(expression_data)
                dataset_labels.extend([len(cell_type_data) - 1] * adata_hvg.n_obs)
    
    if not cell_type_data:
        raise ValueError(f"No {cell_type} data found")
    
    # Combine all datasets
    combined_data = np.vstack(cell_type_data)
    dataset_labels = np.array(dataset_labels)
    
    print(f"  Combined {cell_type} data: {combined_data.shape[0]} cells × {combined_data.shape[1]} genes")
    print(f"  From {len(cell_type_data)} datasets")
    
    return combined_data, dataset_labels

def prepare_icp_data(expression_data, dataset_labels):
    """Prepare data for ICP by splitting into environments based on datasets"""
    unique_datasets = np.unique(dataset_labels)
    
    # Split data by dataset (environment)
    icp_data = []
    for dataset_id in unique_datasets:
        dataset_mask = dataset_labels == dataset_id
        dataset_data = expression_data[dataset_mask, :]
        icp_data.append(dataset_data)
    
    print(f"  Prepared {len(icp_data)} environments for ICP")
    for i, env_data in enumerate(icp_data):
        print(f"    Environment {i}: {env_data.shape[0]} cells")
    
    return icp_data

def run_icp_for_gene(icp_data, target_gene_idx, gene_names, alpha=0.05, verbose=False):
    """Run ICP for a single target gene using Python implementation"""
    result = icp.fit(
        data=icp_data,
        target=target_gene_idx,
        alpha=alpha,
        precompute=True,
        verbose=verbose
    )
    
    # Extract causal parents
    if result.estimate is not None:
        causal_parents = list(result.estimate)
    else:
        causal_parents = []
    
    return causal_parents, result.pvalues

def run_icp_r_for_gene(combined_data, environment_labels, target_gene_idx, gene_names, alpha=0.05):
    """Run ICP for a single target gene using R implementation"""
    # Import R's ICP package
    icp_r = importr('InvariantCausalPrediction')
    base = importr('base')
    
    # Prepare data for R
    n_genes = combined_data.shape[1]
    
    # Create predictor matrix (all genes except target)
    predictor_indices = [i for i in range(n_genes) if i != target_gene_idx]
    X = combined_data[:, predictor_indices]
    Y = combined_data[:, target_gene_idx]
    
    # Log data statistics for debugging
    print(f"    Target gene: {gene_names[target_gene_idx]}")
    print(f"    Y statistics: min={Y.min():.3f}, max={Y.max():.3f}, mean={Y.mean():.3f}, std={Y.std():.3f}")
    print(f"    X statistics: min={X.min():.3f}, max={X.max():.3f}, mean={X.mean():.3f}, std={X.std():.3f}")
    print(f"    Environment distribution: {np.bincount(environment_labels)}")
    
    # Convert to R objects using explicit vector types (fix from test_r_icp.py)
    r_X = ro.r.matrix(ro.FloatVector(X.flatten()), nrow=X.shape[0], ncol=X.shape[1])
    r_Y = ro.FloatVector(Y.flatten())  # Use explicit FloatVector
    r_env = ro.IntVector(environment_labels.astype(int))  # Use explicit IntVector
    
    # Print dimensions for debugging
    r_X_dim = list(base.dim(r_X))
    r_Y_len = base.length(r_Y)[0]
    r_env_len = base.length(r_env)[0]
    
    print(f"    R matrix dimensions: {r_X_dim[0]} rows × {r_X_dim[1]} columns")
    print(f"    R Y length: {r_Y_len}, R env length: {r_env_len}")
    print(f"    Expected subsets: 2^{r_X_dim[1]} - 1 = {2**r_X_dim[1] - 1}")
    print(f"    Alpha parameter: {alpha}")
    
    # Run ICP in R with more sensitive parameters
    print(f"    Running R ICP with parameters:")
    print(f"      selection='lasso', test='normal', stopIfEmpty=False")
    
    result = icp_r.ICP(
        X=r_X,
        Y=r_Y,
        ExpInd=r_env,
        alpha=alpha,
        selection="lasso",  # Use lasso for variable selection
        test="normal",      # Use normal test (default)
        stopIfEmpty=False   # Don't stop if empty set is accepted
    )
    
    # Log detailed results for debugging
    print(f"    ICP result structure:")
    result_names = list(result.names)
    print(f"      Available result fields: {result_names}")
    
    # Extract and log accepted sets
    accepted_sets = result.rx2('acceptedSets')
    print(f"    Accepted sets: {accepted_sets}")
    print(f"    Accepted sets type: {type(accepted_sets)}")
    print(f"    Accepted sets is NULL: {accepted_sets == ro.NULL}")
    
    # Extract and log maximinCoefficients if available
    try:
        maximin_coeff = result.rx2('maximinCoefficients')
        if maximin_coeff != ro.NULL:
            print(f"    Maximin coefficients: {list(maximin_coeff)}")
        else:
            print(f"    Maximin coefficients: NULL")
    except:
        print(f"    Maximin coefficients: not available")
    
    # Extract and log confidence intervals if available
    try:
        conf_int = result.rx2('ConfInt')
        if conf_int != ro.NULL:
            print(f"    Confidence intervals available")
        else:
            print(f"    Confidence intervals: NULL")
    except:
        print(f"    Confidence intervals: not available")
    
    if accepted_sets != ro.NULL:
        # Get the accepted set (causal parents)
        # R indices are 1-based, convert to 0-based Python indices
        causal_parents_r = list(accepted_sets)
        print(f"    Raw accepted set from R (1-based): {causal_parents_r}")
        causal_parents = [int(idx) - 1 for idx in causal_parents_r if int(idx) <= len(predictor_indices)]
        print(f"    Converted to 0-based indices: {causal_parents}")
        # Map back to original gene indices
        causal_parents = [predictor_indices[idx] for idx in causal_parents if idx < len(predictor_indices)]
        print(f"    Mapped to original gene indices: {causal_parents}")
        if causal_parents:
            causal_gene_names = [gene_names[idx] for idx in causal_parents]
            print(f"    Causal parent genes: {causal_gene_names}")
    else:
        causal_parents = []
        print(f"    No accepted sets found (empty result)")
    
    # Get p-values if available
    pvalues = {}
    try:
        pval_result = result.rx2('pvalues')
        if pval_result != ro.NULL:
            pval_list = list(pval_result)
            pvalues = dict(zip(range(len(predictor_indices)), pval_list))
            print(f"    P-values available: min={min(pval_list):.6f}, max={max(pval_list):.6f}")
        else:
            print(f"    P-values: NULL")
    except Exception as e:
        print(f"    P-values extraction failed: {e}")
    
    return causal_parents, pvalues

def build_causal_matrix(icp_data, hvg_list, alpha=0.05, max_genes=50, use_r=False):
    """Build causal adjacency matrix using ICP"""
    n_genes = len(hvg_list)
    
    # Limit number of genes for computational feasibility
    if n_genes > max_genes:
        print(f"  Limiting analysis to top {max_genes} genes (out of {n_genes}) for computational feasibility")
        hvg_subset = hvg_list[:max_genes]
        n_genes = max_genes
        
        # Update icp_data to only include subset of genes
        icp_data = [env_data[:, :max_genes] for env_data in icp_data]
    else:
        hvg_subset = hvg_list
    
    # Initialize causal matrix (rows = targets, cols = predictors)
    causal_matrix = np.zeros((n_genes, n_genes))
    
    implementation = "R" if use_r else "Python"
    print(f"  Running ICP ({implementation}) for {n_genes} target genes...")
    
    if use_r:
        # For R implementation, we need combined data and environment labels
        combined_data = np.vstack(icp_data)
        environment_labels = []
        for env_idx, env_data in enumerate(icp_data):
            environment_labels.extend([env_idx] * env_data.shape[0])
        environment_labels = np.array(environment_labels)
        
        for target_idx in range(n_genes):
            target_gene = hvg_subset[target_idx]
            print(f"    Processing target gene {target_idx + 1}/{n_genes}: {target_gene}")
            
            # Run R ICP for this target gene
            try:
                causal_parents, pvalues = run_icp_r_for_gene(
                    combined_data, environment_labels, target_idx, hvg_subset, alpha=alpha
                )
                
                # Fill in causal matrix
                for parent_idx in causal_parents:
                    if parent_idx != target_idx:  # No self-loops
                        causal_matrix[target_idx, parent_idx] = 1
                
                print(f"      Found {len(causal_parents)} causal parents")
            except Exception as e:
                print(f"    Error running R ICP for gene {target_gene}: {e}")
                raise
    else:
        # Use Python implementation
        for target_idx in range(n_genes):
            target_gene = hvg_subset[target_idx]
            print(f"    Processing target gene {target_idx + 1}/{n_genes}: {target_gene}")
            
            # Run ICP for this target gene
            try:
                causal_parents, pvalues = run_icp_for_gene(
                    icp_data, target_idx, hvg_subset, alpha=alpha, verbose=False
                )
                
                # Fill in causal matrix
                for parent_idx in causal_parents:
                    if parent_idx != target_idx:  # No self-loops
                        causal_matrix[target_idx, parent_idx] = 1
                
                print(f"      Found {len(causal_parents)} causal parents")
            except Exception as e:
                print(f"    Error running ICP for gene {target_gene}: {e}")
                raise
    
    return causal_matrix, hvg_subset

def save_causal_model(causal_matrix, gene_names, output_path, cell_type, alpha, implementation="Python"):
    """Save causal model to JSON file"""
    print(f"  Saving {cell_type} causal model to {output_path}...")
    
    # Convert numpy array to list for JSON serialization
    causal_matrix_list = causal_matrix.tolist()
    
    # Count edges
    n_edges = int(np.sum(causal_matrix))
    
    model_data = {
        "cell_type": cell_type,
        "method": f"Invariant Causal Prediction (ICP) - {implementation}",
        "alpha": alpha,
        "n_genes": len(gene_names),
        "n_edges": n_edges,
        "gene_names": gene_names,
        "causal_matrix": causal_matrix_list,
        "description": "Causal adjacency matrix where causal_matrix[i][j] = 1 indicates gene j causally affects gene i"
    }
    
    with open(output_path, 'w') as f:
        json.dump(model_data, f, indent=2)
    
    print(f"    Saved causal model with {n_edges} edges among {len(gene_names)} genes")

def main():
    parser = argparse.ArgumentParser(description="Generate causal models using ICP for CD4 and CD8 T cells")
    parser.add_argument("converted_data_path", type=str, help="Path to converted data directory")
    parser.add_argument("--hvg_file", type=str, default="highly_variable_genes.json", 
                       help="Highly variable genes file (default: highly_variable_genes.json)")
    parser.add_argument("--alpha", type=float, default=0.1, 
                       help="Significance level for ICP (default: 0.1, higher = more sensitive)")
    parser.add_argument("--max_genes", type=int, default=50,
                       help="Maximum number of genes to analyze (default: 50)")
    parser.add_argument("--max_cells_per_dataset", type=int, default=1000,
                       help="Maximum cells per dataset to reduce computation (default: 1000)")
    parser.add_argument("--use_r", action="store_true",
                       help="Use R's ICP implementation instead of Python (requires rpy2 and R ICP package)")
    
    args = parser.parse_args()
    
    # Set up paths
    converted_data_path = Path(args.converted_data_path)
    datasets_json_path = converted_data_path / "datasets.json"
    unified_dir = converted_data_path / "h5ads_unified_genes"
    hvg_path = converted_data_path / args.hvg_file
    
    # Validate input files
    if not datasets_json_path.exists():
        print(f"Error: {datasets_json_path} not found")
        sys.exit(1)
    
    if not unified_dir.exists():
        print(f"Error: {unified_dir} not found")
        sys.exit(1)
    
    if not hvg_path.exists():
        print(f"Error: {hvg_path} not found")
        print("Run find_highly_variable_genes.py first to generate highly variable genes")
        sys.exit(1)
    
    # Load data
    print("Loading datasets and highly variable genes...")
    datasets = load_datasets_json(datasets_json_path)
    hvg_list = load_highly_variable_genes(hvg_path)
    
    print(f"Found {len(datasets)} datasets")
    print(f"Found {len(hvg_list)} highly variable genes")
    
    # Process each cell type
    for cell_type in ['CD4', 'CD8']:
        print(f"\n{'='*50}")
        print(f"Processing {cell_type} T cells")
        print(f"{'='*50}")
        
        try:
            # Load cell type data
            expression_data, dataset_labels = load_cell_type_data(
                datasets, unified_dir, cell_type, hvg_list, args.max_cells_per_dataset
            )
            
            # Prepare data for ICP
            icp_data = prepare_icp_data(expression_data, dataset_labels)
            
            # Print environment summary before ICP
            print(f"  ICP Environment Summary:")
            print(f"    Total environments: {len(icp_data)}")
            total_cells = sum(env_data.shape[0] for env_data in icp_data)
            print(f"    Total cells across all environments: {total_cells}")
            for i, env_data in enumerate(icp_data):
                print(f"    Environment {i}: {env_data.shape[0]} cells")
            
            # Check if we have enough environments
            if len(icp_data) < 2:
                print(f"  Warning: Only {len(icp_data)} environment(s) found for {cell_type}. ICP requires multiple environments.")
                print(f"  Skipping {cell_type} causal model generation.")
                continue
            
            # Build causal matrix
            implementation = "R" if args.use_r else "Python"
            print(f"  Building causal model using ICP ({implementation}, alpha={args.alpha})...")
            
            if args.use_r:
                # Test R availability first
                importr('InvariantCausalPrediction')
                causal_matrix, gene_subset = build_causal_matrix(
                    icp_data, hvg_list, alpha=args.alpha, max_genes=args.max_genes, use_r=True
                )
            else:
                causal_matrix, gene_subset = build_causal_matrix(
                    icp_data, hvg_list, alpha=args.alpha, max_genes=args.max_genes, use_r=False
                )
            
            # Save causal model
            suffix = "_r" if args.use_r else ""
            output_path = converted_data_path / f"{cell_type.lower()}_causal_model{suffix}.json"
            save_causal_model(causal_matrix, gene_subset, output_path, cell_type, args.alpha, implementation)
            
        except Exception as e:
            print(f"  Error processing {cell_type}: {e}")
            continue
    
    print(f"\n{'='*50}")
    print("Summary")
    print(f"{'='*50}")
    
    # Check which models were generated
    suffix = "_r" if args.use_r else ""
    cd4_model_path = converted_data_path / f"cd4_causal_model{suffix}.json"
    cd8_model_path = converted_data_path / f"cd8_causal_model{suffix}.json"
    
    if cd4_model_path.exists():
        print(f"✓ CD4 causal model saved to: {cd4_model_path}")
    else:
        print("✗ CD4 causal model not generated")
    
    if cd8_model_path.exists():
        print(f"✓ CD8 causal model saved to: {cd8_model_path}")
    else:
        print("✗ CD8 causal model not generated")
    
    print(f"\nParameters used:")
    print(f"  Implementation: {'R' if args.use_r else 'Python'}")
    print(f"  Alpha (significance level): {args.alpha}")
    print(f"  Max genes analyzed: {args.max_genes}")
    print(f"  Max cells per dataset: {args.max_cells_per_dataset}")

if __name__ == "__main__":
    main()
