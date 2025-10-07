#!/usr/bin/env python3
"""
Script to find highly variable genes across all unified h5ad files using scanpy
"""

import argparse
import sys
import json
from pathlib import Path
import pandas as pd
import anndata as ad
import scanpy as sc
import numpy as np
from collections import Counter
from sklearn.utils import resample

def subsample_anndata(adata, ratio):
    """Subsample an AnnData object by the given ratio"""
    if ratio >= 1.0:
        return adata
    
    n_cells = adata.n_obs
    n_subsample = max(1, int(n_cells * ratio))  # At least 1 cell
    
    # Randomly sample cell indices
    cell_indices = resample(range(n_cells), n_samples=n_subsample, random_state=42, replace=False)
    
    return adata[cell_indices, :].copy()

def load_unified_h5ads(unified_dir, subsample_ratio=1.0):
    """Load all unified h5ad files, optionally subsampling them"""
    h5ad_files = list(unified_dir.glob("*.h5ad"))
    
    if not h5ad_files:
        print(f"Error: No h5ad files found in {unified_dir}")
        sys.exit(1)
    
    print(f"Found {len(h5ad_files)} unified h5ad files")
    if subsample_ratio < 1.0:
        print(f"Will subsample each file to {subsample_ratio:.1%} of cells")
    
    all_adatas = []
    for h5ad_file in h5ad_files:
        print(f"  Loading {h5ad_file.name}...")
        adata = ad.read_h5ad(h5ad_file)
        original_cells = adata.n_obs
        
        # Subsample if requested
        if subsample_ratio < 1.0:
            adata = subsample_anndata(adata, subsample_ratio)
            print(f"    Subsampled from {original_cells} to {adata.n_obs} cells × {adata.n_vars} genes")
        else:
            print(f"    {adata.n_obs} cells × {adata.n_vars} genes")
        
        all_adatas.append(adata)
    
    return all_adatas

def combine_datasets(all_adatas):
    """Combine all datasets into one AnnData object"""
    print(f"\nCombining {len(all_adatas)} datasets...")
    
    # Concatenate all datasets
    combined_adata = ad.concat(all_adatas, axis=0, join='outer', fill_value=0)
    
    # Make variable names unique (though they should already be the same)
    combined_adata.var_names_make_unique()
    
    print(f"Combined dataset: {combined_adata.n_obs} cells × {combined_adata.n_vars} genes")
    
    return combined_adata

def find_highly_variable_genes(adata, n_top_genes):
    """Find highly variable genes using scanpy"""
    print(f"\nFinding top {n_top_genes} highly variable genes...")
    
    # Make a copy to avoid modifying the original
    adata_copy = adata.copy()
    
    # Find highly variable genes on raw count data
    print("  Computing highly variable genes on raw counts...")
    sc.pp.highly_variable_genes(
        adata_copy, 
        n_top_genes=n_top_genes,
        min_mean=0.0125,
        max_mean=3,
        min_disp=0.5,
        flavor='seurat_v3'
    )
    
    # Now do normalization for any downstream analysis
    print("  Normalizing data...")
    sc.pp.normalize_total(adata_copy, target_sum=1e4)
    sc.pp.log1p(adata_copy)
    
    # Get the highly variable genes
    hvg_mask = adata_copy.var['highly_variable']
    highly_variable_genes = adata_copy.var.index[hvg_mask].tolist()
    
    print(f"  Found {len(highly_variable_genes)} highly variable genes")
    
    # Print all available columns to see what scanpy created
    hvg_var_data = adata_copy.var[hvg_mask]
    print(f"  All available columns in var: {list(adata_copy.var.columns)}")
    print(f"  HVG-specific columns: {list(hvg_var_data.columns)}")
    
    # Use whatever columns are available for statistics
    hvg_stats = hvg_var_data
    
    # Show basic statistics if we have numeric columns
    numeric_cols = hvg_stats.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        print(f"  Numeric columns available: {list(numeric_cols)}")
        for col in numeric_cols:
            print(f"  {col} range: {hvg_stats[col].min():.4f} - {hvg_stats[col].max():.4f}")
    
    # Show top 10 genes by the first numeric column (as a fallback)
    if len(numeric_cols) > 0:
        sort_col = numeric_cols[0]
        top_hvgs = hvg_stats.sort_values(sort_col, ascending=False).head(10)
        print(f"\nTop 10 highly variable genes by {sort_col}:")
        for gene, row in top_hvgs.iterrows():
            values_str = ", ".join([f"{col}={row[col]:.4f}" for col in numeric_cols[:3]])  # Show first 3 numeric cols
            print(f"  {gene}: {values_str}")
    else:
        print(f"\nTop 10 highly variable genes:")
        for gene in hvg_stats.head(10).index:
            print(f"  {gene}")
    
    return highly_variable_genes, adata_copy.var[hvg_mask]

def validate_hvg_across_datasets(all_adatas, hvg_list):
    """Validate that HVGs are present across all datasets"""
    print(f"\nValidating HVGs across individual datasets...")
    
    hvg_set = set(hvg_list)
    dataset_gene_counts = []
    
    for i, adata in enumerate(all_adatas):
        dataset_genes = set(adata.var.index)
        hvg_in_dataset = hvg_set.intersection(dataset_genes)
        dataset_gene_counts.append(len(hvg_in_dataset))
        print(f"  Dataset {i+1}: {len(hvg_in_dataset)}/{len(hvg_list)} HVGs present")
    
    min_hvgs = min(dataset_gene_counts)
    max_hvgs = max(dataset_gene_counts)
    
    if min_hvgs == max_hvgs == len(hvg_list):
        print(f"  ✓ All {len(hvg_list)} HVGs are present in all datasets")
    else:
        print(f"  WARNING: HVG presence varies across datasets ({min_hvgs}-{max_hvgs})")
    
    return dataset_gene_counts

def save_hvg_results(hvg_list, hvg_stats, output_path, n_top_genes):
    """Save highly variable genes to JSON file"""
    print(f"\nSaving results to {output_path}...")
    
    # Create results dictionary
    results = {
        "n_top_genes_requested": n_top_genes,
        "n_genes_found": len(hvg_list),
        "highly_variable_genes": hvg_list,
        "method": "scanpy seurat_v3",
        "statistics": {},
        "top_10_genes_by_dispersion": []
    }
    
    # Add top 10 genes with their statistics (using available columns)
    numeric_cols = hvg_stats.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        # Add statistics for available numeric columns
        for col in numeric_cols:
            results["statistics"][f"{col}_range"] = [float(hvg_stats[col].min()), float(hvg_stats[col].max())]
        
        # Sort by first numeric column and add top 10
        sort_col = numeric_cols[0]
        top_10 = hvg_stats.sort_values(sort_col, ascending=False).head(10)
        for gene, row in top_10.iterrows():
            gene_stats = {"gene": gene}
            for col in numeric_cols:
                gene_stats[col] = float(row[col])
            results["top_10_genes_by_dispersion"].append(gene_stats)
    else:
        # No numeric columns, just add gene names
        for gene in hvg_stats.head(10).index:
            results["top_10_genes_by_dispersion"].append({"gene": gene})
    
    # Save to JSON
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"  Saved {len(hvg_list)} highly variable genes")
    
    # Also save just the gene list for convenience
    gene_list_path = output_path.parent / "highly_variable_genes_list.json"
    with open(gene_list_path, 'w') as f:
        json.dump(hvg_list, f, indent=2)
    
    print(f"  Saved gene list to {gene_list_path}")

def main():
    parser = argparse.ArgumentParser(description="Find highly variable genes across unified h5ad files")
    parser.add_argument("converted_data_path", type=str, help="Path to converted data directory")
    parser.add_argument("-n", "--n_genes", type=int, default=100, help="Number of top highly variable genes to find (default: 100)")
    parser.add_argument("--output", type=str, default="highly_variable_genes.json", help="Output filename (default: highly_variable_genes.json)")
    parser.add_argument("--subsample", type=float, default=1.0, help="Subsample ratio for each h5ad file to reduce memory usage (default: 1.0 = no subsampling)")
    
    args = parser.parse_args()
    
    # Set up paths
    converted_data_path = Path(args.converted_data_path)
    unified_dir = converted_data_path / "h5ads_unified_genes"
    output_path = converted_data_path / args.output
    
    if not converted_data_path.exists():
        print(f"Error: {converted_data_path} not found")
        sys.exit(1)
    
    if not unified_dir.exists():
        print(f"Error: {unified_dir} not found")
        print(f"Make sure you've run analyze_gene_overlap.py first to create unified h5ad files")
        sys.exit(1)
    
    # Load all unified h5ad files
    all_adatas = load_unified_h5ads(unified_dir, args.subsample)
    
    # Combine datasets
    combined_adata = combine_datasets(all_adatas)
    
    # Find highly variable genes
    hvg_list, hvg_stats = find_highly_variable_genes(combined_adata, args.n_genes)
    
    # Validate across individual datasets
    validate_hvg_across_datasets(all_adatas, hvg_list)
    
    # Save results
    save_hvg_results(hvg_list, hvg_stats, output_path, args.n_genes)
    
    print(f"\n=== Summary ===")
    print(f"Processed {len(all_adatas)} unified h5ad files")
    if args.subsample < 1.0:
        print(f"Subsample ratio: {args.subsample:.1%}")
    print(f"Combined dataset: {combined_adata.n_obs} cells × {combined_adata.n_vars} genes")
    print(f"Found {len(hvg_list)} highly variable genes")
    print(f"Results saved to: {output_path}")

if __name__ == "__main__":
    main()
