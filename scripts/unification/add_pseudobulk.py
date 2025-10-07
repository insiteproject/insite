#!/usr/bin/env python3
"""
Script to add pseudobulk expression profiles to data objects based on unified h5ad files
by aggregating expression data by patient ID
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

def compute_pseudobulk_expression(adata):
    """Compute pseudobulk expression by aggregating cells by patient ID"""
    # Check if 'patient' column exists
    if 'patient' not in adata.obs.columns:
        raise ValueError("'patient' column not found in AnnData object")
    
    # Get unique patients
    patients = adata.obs['patient'].unique()
    print(f"    Found {len(patients)} unique patients")
    
    # Initialize pseudobulk matrix
    # Rows = patients, Columns = genes
    pseudobulk_matrix = np.zeros((len(patients), adata.n_vars))
    
    # Aggregate expression by patient
    for i, patient in enumerate(patients):
        patient_mask = adata.obs['patient'] == patient
        patient_cells = adata[patient_mask, :]
        
        # Sum expression across all cells for this patient
        if hasattr(patient_cells.X, 'toarray'):
            # Handle sparse matrices
            patient_sum = np.array(patient_cells.X.sum(axis=0)).flatten()
        else:
            # Handle dense matrices
            patient_sum = np.sum(patient_cells.X, axis=0)
        
        pseudobulk_matrix[i, :] = patient_sum
    
    # Create pseudobulk AnnData object
    pseudobulk_adata = ad.AnnData(X=pseudobulk_matrix)
    pseudobulk_adata.obs.index = patients
    pseudobulk_adata.obs['patient_id'] = patients
    pseudobulk_adata.var.index = adata.var.index
    pseudobulk_adata.var = adata.var.copy()
    
    return pseudobulk_adata

def add_pseudobulk_to_datasets(datasets, unified_dir):
    """Add pseudobulk expression profiles to each data object"""
    print("Adding pseudobulk expression profiles to data objects...")
    
    # Create a deep copy of the datasets
    datasets_with_pseudobulk = json.loads(json.dumps(datasets))
    
    total_objects = sum(len(dataset["data_objects"]) for dataset in datasets_with_pseudobulk)
    processed_objects = 0
    
    for dataset in datasets_with_pseudobulk:
        for data_obj in dataset["data_objects"]:
            processed_objects += 1
            print(f"  Processing data object {processed_objects}/{total_objects}: {data_obj['t_cell_subtype']} {data_obj['location']}")
            
            # Get the h5ad filename from the data object
            h5ad_path = data_obj["anndata_object"]["h5ad_path"]
            h5ad_filename = Path(h5ad_path).name
            
            # Look for corresponding unified h5ad file
            unified_h5ad_path = unified_dir / h5ad_filename
            
            if not unified_h5ad_path.exists():
                print(f"    Error: Unified h5ad file not found: {unified_h5ad_path}")
                sys.exit(1)
            
            try:
                # Load the unified h5ad file
                print(f"    Loading {unified_h5ad_path.name}...")
                adata = ad.read_h5ad(unified_h5ad_path)
                
                # Compute pseudobulk expression profile
                pseudobulk_adata = compute_pseudobulk_expression(adata)
                
                # Convert pseudobulk data to serializable format
                # Store as list of dictionaries with patient_id and expression values
                pseudobulk_data = []
                for i, patient_id in enumerate(pseudobulk_adata.obs['patient_id']):
                    if hasattr(pseudobulk_adata.X, 'toarray'):
                        expression_values = pseudobulk_adata.X[i, :].toarray().flatten().tolist()
                    else:
                        expression_values = pseudobulk_adata.X[i, :].tolist()
                    
                    pseudobulk_data.append({
                        "patient_id": str(patient_id),
                        "expression": expression_values
                    })
                
                data_obj["pseudobulk_expression"] = pseudobulk_data
                
                print(f"    Added pseudobulk expression for {len(pseudobulk_data)} patients with {pseudobulk_adata.n_vars} genes")
                
            except Exception as e:
                print(f"    Error processing {unified_h5ad_path}: {e}")
                sys.exit(1)
    
    return datasets_with_pseudobulk

def main():
    parser = argparse.ArgumentParser(description="Add pseudobulk expression profiles to data objects")
    parser.add_argument("converted_data_path", type=str, help="Path to converted data directory containing datasets.json and h5ads_unified_genes/")
    parser.add_argument("--output", type=str, default="datasets_with_pseudobulk.json",
                       help="Output filename (default: datasets_with_pseudobulk.json)")
    
    args = parser.parse_args()
    
    # Set up paths
    converted_data_path = Path(args.converted_data_path)
    datasets_json_path = converted_data_path / "datasets.json"
    unified_dir = converted_data_path / "h5ads_unified_genes"
    
    # Validate input files
    if not datasets_json_path.exists():
        print(f"Error: {datasets_json_path} not found")
        sys.exit(1)
    
    if not unified_dir.exists():
        print(f"Error: {unified_dir} not found")
        sys.exit(1)
    
    # Load datasets
    print(f"Loading datasets from {datasets_json_path}...")
    datasets = load_datasets_json(datasets_json_path)
    print(f"Found {len(datasets)} datasets with {sum(len(d['data_objects']) for d in datasets)} data objects")
    
    # Check unified h5ad files
    unified_files = list(unified_dir.glob("*.h5ad"))
    print(f"Found {len(unified_files)} unified h5ad files in {unified_dir}")
    
    # Add pseudobulk expression profiles
    datasets_with_pseudobulk = add_pseudobulk_to_datasets(datasets, unified_dir)
    
    # Save the new datasets JSON
    output_path = converted_data_path / args.output
    print(f"Saving datasets with pseudobulk expression profiles to {output_path}...")
    with open(output_path, 'w') as f:
        json.dump(datasets_with_pseudobulk, f, indent=2)
    
    # Summary
    print(f"\n=== Summary ===")
    total_objects = sum(len(dataset["data_objects"]) for dataset in datasets_with_pseudobulk)
    objects_with_pseudobulk = sum(
        1 for dataset in datasets_with_pseudobulk 
        for obj in dataset["data_objects"] 
        if obj.get("pseudobulk_expression") is not None
    )
    
    print(f"Total data objects: {total_objects}")
    print(f"Objects with pseudobulk expression profiles: {objects_with_pseudobulk}")
    print(f"Datasets with pseudobulk profiles saved to: {output_path}")

if __name__ == "__main__":
    main()
