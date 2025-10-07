#!/usr/bin/env python3
"""
Script to add mean expression profiles to data objects based on unified h5ad files
and highly variable genes list
"""

import os
import json
import argparse
import sys
from pathlib import Path
import pandas as pd
import numpy as np
import anndata as ad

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

def compute_mean_expression(adata, hvg_list):
    """Compute mean and standard deviation expression for highly variable genes"""
    # Ensure we're working with the raw counts or normalized data
    if adata.raw is not None:
        # Use raw data if available
        gene_names = list(adata.raw.var.index)
        expression_data = adata.raw.X
    else:
        # Use main data
        gene_names = list(adata.var.index)
        expression_data = adata.X
    
    # Find indices of highly variable genes in the data
    hvg_indices = []
    missing_genes = []
    
    for hvg in hvg_list:
        if hvg in gene_names:
            hvg_indices.append(gene_names.index(hvg))
        else:
            missing_genes.append(hvg)
    
    if missing_genes:
        print(f"    Warning: {len(missing_genes)} HVGs not found in data: {missing_genes[:5]}...")
    
    if len(hvg_indices) == 0:
        print(f"    Error: No highly variable genes found in data")
        return None
    
    # Extract expression data for HVGs
    if hasattr(expression_data, 'toarray'):
        # Handle sparse matrices
        hvg_expression = expression_data[:, hvg_indices].toarray()
    else:
        # Handle dense matrices
        hvg_expression = expression_data[:, hvg_indices]
    
    # Compute mean and standard deviation across cells
    mean_expression = np.mean(hvg_expression, axis=0)
    std_expression = np.std(hvg_expression, axis=0)
    
    # Create ordered arrays matching hvg_list order
    ordered_mean_std_expression = [[0.0, 0.0] for _ in range(len(hvg_list))]
    hvg_to_index = {hvg: i for i, hvg in enumerate(hvg_list)}
    
    for i, hvg_idx in enumerate(hvg_indices):
        hvg_name = gene_names[hvg_idx]
        ordered_idx = hvg_to_index[hvg_name]
        ordered_mean_std_expression[ordered_idx] = [float(mean_expression[i]), float(std_expression[i])]
    
    return ordered_mean_std_expression

def add_mean_expression_to_datasets(datasets, unified_dir, hvg_list):
    """Add mean expression profiles to each data object"""
    print("Adding mean expression profiles to data objects...")
    
    # Create a deep copy of the datasets
    datasets_with_expression = json.loads(json.dumps(datasets))
    
    total_objects = sum(len(dataset["data_objects"]) for dataset in datasets_with_expression)
    processed_objects = 0
    
    for dataset in datasets_with_expression:
        for data_obj in dataset["data_objects"]:
            processed_objects += 1
            print(f"  Processing data object {processed_objects}/{total_objects}: {data_obj['t_cell_subtype']} {data_obj['location']}")
            
            # Get the h5ad filename from the data object
            h5ad_path = data_obj["anndata_object"]["h5ad_path"]
            h5ad_filename = Path(h5ad_path).name
            
            # Look for corresponding unified h5ad file
            unified_h5ad_path = unified_dir / h5ad_filename
            
            if not unified_h5ad_path.exists():
                print(f"    Warning: Unified h5ad file not found: {unified_h5ad_path}")
                data_obj["mean_expression_profile"] = None
                continue
            
            try:
                # Load the unified h5ad file
                print(f"    Loading {unified_h5ad_path.name}...")
                adata = ad.read_h5ad(unified_h5ad_path)
                
                # Compute mean expression profile
                mean_expression = compute_mean_expression(adata, hvg_list)
                
                if mean_expression is not None:
                    data_obj["mean_expression_profile"] = mean_expression
                    print(f"    Added mean expression profile with {len(mean_expression)} genes (mean, std pairs)")
                else:
                    data_obj["mean_expression_profile"] = None
                    print(f"    Failed to compute mean expression profile")
                
            except Exception as e:
                print(f"    Error processing {unified_h5ad_path}: {e}")
                data_obj["mean_expression_profile"] = None
    
    return datasets_with_expression

def main():
    parser = argparse.ArgumentParser(description="Add mean expression profiles to data objects")
    parser.add_argument("converted_data_path", type=str, help="Path to converted data directory containing datasets.json, h5ads_unified_genes/, and highly_variable_genes_list.json")
    parser.add_argument("--output", type=str, default="datasets_with_expression.json",
                       help="Output filename (default: datasets_with_expression.json)")
    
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
    
    # Add mean expression profiles
    datasets_with_expression = add_mean_expression_to_datasets(datasets, unified_dir, hvg_list)
    
    # Save the new datasets JSON
    output_path = converted_data_path / args.output
    print(f"Saving datasets with mean expression profiles to {output_path}...")
    with open(output_path, 'w') as f:
        json.dump(datasets_with_expression, f, indent=2)
    
    # Summary
    print(f"\n=== Summary ===")
    total_objects = sum(len(dataset["data_objects"]) for dataset in datasets_with_expression)
    objects_with_expression = sum(
        1 for dataset in datasets_with_expression 
        for obj in dataset["data_objects"] 
        if obj.get("mean_expression_profile") is not None
    )
    
    print(f"Total data objects: {total_objects}")
    print(f"Objects with mean expression profiles: {objects_with_expression}")
    print(f"Objects without mean expression profiles: {total_objects - objects_with_expression}")
    print(f"Highly variable genes used: {len(hvg_list)}")
    print(f"Datasets with expression profiles saved to: {output_path}")

if __name__ == "__main__":
    main()
