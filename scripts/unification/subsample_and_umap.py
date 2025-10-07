#!/usr/bin/env python3
"""
Script to subsample converted datasets and compute UMAP coordinates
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
from sklearn.utils import resample

def load_datasets_json(datasets_path):
    """Load the datasets.json file"""
    with open(datasets_path, 'r') as f:
        datasets = json.load(f)
    return datasets

def subsample_anndata(adata, ratio):
    """Subsample an AnnData object by the given ratio"""
    if ratio >= 1.0:
        return adata
    
    n_cells = adata.n_obs
    n_subsample = max(1, int(n_cells * ratio))  # At least 1 cell
    
    # Randomly sample cell indices
    cell_indices = resample(range(n_cells), n_samples=n_subsample, random_state=42, replace=False)
    
    return adata[cell_indices, :].copy()

def load_and_subsample_h5ads(data_dir, datasets, subsample_ratio):
    """Load all h5ad files, subsample them, and combine into one dataset"""
    print(f"Loading and subsampling h5ad files with ratio {subsample_ratio}...")
    
    all_adatas = []
    data_object_info = []  # Track which cells belong to which data object
    
    for dataset in datasets:
        for data_obj in dataset["data_objects"]:
            h5ad_path = data_dir / data_obj["anndata_object"]["h5ad_path"].replace("data/", "")
            
            if not h5ad_path.exists():
                print(f"Warning: {h5ad_path} not found, skipping...")
                continue
            
            print(f"  Loading {h5ad_path.name}...")
            adata = ad.read_h5ad(h5ad_path)
            
            # Subsample
            adata_sub = subsample_anndata(adata, subsample_ratio)
            print(f"    Subsampled from {adata.n_obs} to {adata_sub.n_obs} cells")
            
            # Add metadata to identify which data object these cells belong to
            adata_sub.obs['data_object_id'] = len(data_object_info)
            adata_sub.obs['t_cell_subtype'] = data_obj["t_cell_subtype"]
            adata_sub.obs['location'] = data_obj["location"]
            adata_sub.obs['donor_type'] = data_obj["donor_type"]
            
            all_adatas.append(adata_sub)
            data_object_info.append({
                'data_object': data_obj,
                'n_cells_subsampled': adata_sub.n_obs,
                'cell_start_idx': sum(a.n_obs for a in all_adatas[:-1]),
                'cell_end_idx': sum(a.n_obs for a in all_adatas)
            })
    
    if not all_adatas:
        raise ValueError("No h5ad files found to process")
    
    # Combine all subsampled data
    print(f"Combining {len(all_adatas)} subsampled datasets...")
    combined_adata = ad.concat(all_adatas, axis=0, join='outer', fill_value=0)
    
    # Make variable names unique
    combined_adata.var_names_make_unique()
    
    print(f"Combined dataset: {combined_adata.n_obs} cells, {combined_adata.n_vars} genes")
    
    return combined_adata, data_object_info

def compute_umap(adata):
    """Compute UMAP coordinates for the combined dataset"""
    print("Computing UMAP coordinates...")
    
    # Find highly variable genes on raw count data first
    print("  Finding highly variable genes...")
    sc.pp.highly_variable_genes(adata, min_mean=0.0125, max_mean=3, min_disp=0.5, flavor='seurat_v3')
    adata.raw = adata
    adata = adata[:, adata.var.highly_variable]
    
    # Basic preprocessing
    print("  Preprocessing...")
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    
    # Scale data
    print("  Scaling data...")
    sc.pp.scale(adata, max_value=10)
    
    # PCA
    print("  Computing PCA...")
    sc.tl.pca(adata, svd_solver='arpack')
    
    # Compute neighborhood graph
    print("  Computing neighborhood graph...")
    sc.pp.neighbors(adata, n_neighbors=10, n_pcs=40)
    
    # Compute UMAP
    print("  Computing UMAP...")
    sc.tl.umap(adata, random_state=42)
    
    print(f"  UMAP coordinates computed: {adata.obsm['X_umap'].shape}")
    
    return adata

def create_datasets_with_umap(datasets, data_object_info, umap_coords):
    """Create new datasets JSON with UMAP coordinates added to each data object"""
    print("Adding UMAP coordinates to datasets...")
    
    # Create a deep copy of the datasets
    datasets_with_umap = json.loads(json.dumps(datasets))
    
    # Add UMAP coordinates to each data object
    for info in data_object_info:
        data_obj = info['data_object']
        start_idx = info['cell_start_idx']
        end_idx = info['cell_end_idx']
        
        # Extract UMAP coordinates for this data object's cells
        obj_umap_coords = umap_coords[start_idx:end_idx]
        
        # Convert to list of [x, y] pairs
        umap_list = obj_umap_coords.tolist()
        
        # Find the corresponding data object in the new datasets structure
        for dataset in datasets_with_umap:
            for new_data_obj in dataset["data_objects"]:
                if (new_data_obj["t_cell_subtype"] == data_obj["t_cell_subtype"] and
                    new_data_obj["location"] == data_obj["location"] and
                    new_data_obj["cell_count"] == data_obj["cell_count"] and
                    new_data_obj["anndata_object"]["h5ad_path"] == data_obj["anndata_object"]["h5ad_path"]):
                    
                    new_data_obj["subsampled_umap"] = umap_list
                    print(f"  Added {len(umap_list)} UMAP coordinates to {new_data_obj['t_cell_subtype']} {new_data_obj['location']}")
                    break
    
    return datasets_with_umap

def main():
    parser = argparse.ArgumentParser(description="Subsample datasets and compute UMAP coordinates")
    parser.add_argument("converted_data_path", type=str, help="Path to converted data directory containing datasets.json and data/")
    parser.add_argument("--subsample_ratio", type=float, default=0.01, help="Subsample ratio (default: 0.01 = 1%)")
    parser.add_argument("--output", type=str, default="datasets_with_umap.json", help="Output filename (default: datasets_with_umap.json)")
    
    args = parser.parse_args()
    
    # Set up paths
    converted_data_path = Path(args.converted_data_path)
    datasets_json_path = converted_data_path / "datasets.json"
    data_dir = converted_data_path / "h5ads_unified_genes"
    
    if not datasets_json_path.exists():
        print(f"Error: {datasets_json_path} not found")
        sys.exit(1)
    
    if not data_dir.exists():
        print(f"Error: {data_dir} not found")
        sys.exit(1)
    
    # Load datasets
    print(f"Loading datasets from {datasets_json_path}...")
    datasets = load_datasets_json(datasets_json_path)
    print(f"Found {len(datasets)} datasets with {sum(len(d['data_objects']) for d in datasets)} data objects")
    
    # Load and subsample h5ad files
    combined_adata, data_object_info = load_and_subsample_h5ads(data_dir, datasets, args.subsample_ratio)
    
    # Save the combined subsampled data
    combined_output_path = converted_data_path / "full_subsampled.h5ad"
    print(f"Saving combined subsampled data to {combined_output_path}...")
    combined_adata.write_h5ad(combined_output_path)
    
    # Compute UMAP
    combined_adata = compute_umap(combined_adata)
    
    # Extract UMAP coordinates
    umap_coords = combined_adata.obsm['X_umap']
    
    # Create datasets with UMAP
    datasets_with_umap = create_datasets_with_umap(datasets, data_object_info, umap_coords)
    
    # Save the new datasets JSON
    output_path = converted_data_path / args.output
    print(f"Saving datasets with UMAP to {output_path}...")
    with open(output_path, 'w') as f:
        json.dump(datasets_with_umap, f, indent=2)
    
    print(f"\n=== Summary ===")
    print(f"Subsample ratio: {args.subsample_ratio}")
    print(f"Total cells after subsampling: {combined_adata.n_obs}")
    print(f"Total genes: {combined_adata.n_vars}")
    print(f"Data objects processed: {len(data_object_info)}")
    print(f"Combined subsampled data saved to: {combined_output_path}")
    print(f"Datasets with UMAP saved to: {output_path}")

if __name__ == "__main__":
    main()
