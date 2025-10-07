#!/usr/bin/env python3
"""
Script to analyze gene overlap across all h5ad files in a converted data directory
"""

import argparse
import sys
from pathlib import Path
import pandas as pd
import anndata as ad
from collections import Counter
import json

# Configuration parameters
MIN_COMMON_GENES = 800  # Minimum number of common genes required across all files

def load_h5ad_gene_names(h5ad_path):
    """Load gene names from an h5ad file"""
    try:
        adata = ad.read_h5ad(h5ad_path)
        return set(adata.var.index), adata.n_vars, adata.n_obs
    except Exception as e:
        print(f"Warning: Failed to load {h5ad_path}: {e}")
        return None, 0, 0

def analyze_gene_overlap(converted_data_path):
    """Analyze gene overlap across all h5ad files"""
    data_dir = Path(converted_data_path) / "h5ads"
    
    if not data_dir.exists():
        print(f"Error: Data directory {data_dir} not found")
        sys.exit(1)
    
    # Find all h5ad files
    h5ad_files = list(data_dir.glob("*.h5ad"))
    
    if not h5ad_files:
        print(f"Error: No h5ad files found in {data_dir}")
        sys.exit(1)
    
    print(f"Found {len(h5ad_files)} h5ad files")
    print(f"Analyzing gene overlap...")
    
    # Load gene names from all files
    all_gene_sets = []
    file_info = []
    
    for i, h5ad_file in enumerate(h5ad_files, 1):
        print(f"  Loading {h5ad_file.name} ({i}/{len(h5ad_files)})...")
        gene_set, n_vars, n_obs = load_h5ad_gene_names(h5ad_file)
        
        if gene_set is not None:
            all_gene_sets.append(gene_set)
            file_info.append({
                'filename': h5ad_file.name,
                'n_genes': n_vars,
                'n_cells': n_obs,
                'gene_set': gene_set
            })
    
    if not all_gene_sets:
        print("Error: No valid h5ad files could be loaded")
        sys.exit(1)
    
    print(f"\nSuccessfully loaded {len(all_gene_sets)} files")
    
    # Calculate statistics
    print(f"\n=== Gene Statistics ===")
    
    # Individual file statistics
    gene_counts = [len(gene_set) for gene_set in all_gene_sets]
    print(f"Gene counts per file:")
    print(f"  Min: {min(gene_counts)}")
    print(f"  Max: {max(gene_counts)}")
    print(f"  Mean: {sum(gene_counts) / len(gene_counts):.1f}")
    print(f"  Median: {sorted(gene_counts)[len(gene_counts)//2]}")
    
    # Find common genes across all files
    common_genes = set.intersection(*all_gene_sets)
    print(f"\nGenes common to ALL {len(all_gene_sets)} files: {len(common_genes)}")
    
    # Check if we have enough common genes
    if len(common_genes) < MIN_COMMON_GENES:
        print(f"\nERROR: Only {len(common_genes)} common genes found, which is below the minimum threshold of {MIN_COMMON_GENES}")
        print(f"Cannot proceed with unified gene conversion - too few common genes")
        sys.exit(1)
    else:
        print(f"✓ Found {len(common_genes)} common genes (above minimum threshold of {MIN_COMMON_GENES})")
    
    # Find union of all genes
    all_genes = set.union(*all_gene_sets)
    print(f"Total unique genes across all files: {len(all_genes)}")
    
    # Calculate gene frequency (how many files each gene appears in)
    gene_frequency = Counter()
    for gene_set in all_gene_sets:
        for gene in gene_set:
            gene_frequency[gene] += 1
    
    # Show distribution of gene frequencies
    freq_distribution = Counter(gene_frequency.values())
    print(f"\nGene frequency distribution:")
    for freq in sorted(freq_distribution.keys(), reverse=True):
        count = freq_distribution[freq]
        percentage = (freq / len(all_gene_sets)) * 100
        print(f"  {count:5d} genes appear in {freq:2d}/{len(all_gene_sets)} files ({percentage:5.1f}%)")
    
    # Show genes that appear in at least 90% of files
    threshold_90 = int(0.9 * len(all_gene_sets))
    frequent_genes = [gene for gene, freq in gene_frequency.items() if freq >= threshold_90]
    print(f"\nGenes appearing in ≥90% of files ({threshold_90}+): {len(frequent_genes)}")
    
    # Show genes that appear in at least 50% of files
    threshold_50 = int(0.5 * len(all_gene_sets))
    common_50_genes = [gene for gene, freq in gene_frequency.items() if freq >= threshold_50]
    print(f"Genes appearing in ≥50% of files ({threshold_50}+): {len(common_50_genes)}")
    
    # Show some example common genes
    if common_genes:
        print(f"\nExample genes common to ALL files:")
        for gene in sorted(list(common_genes))[:20]:
            print(f"  {gene}")
        if len(common_genes) > 20:
            print(f"  ... and {len(common_genes) - 20} more")
    
    # Show files with unusual gene counts
    print(f"\n=== File Details ===")
    
    # Sort files by gene count
    file_info_sorted = sorted(file_info, key=lambda x: x['n_genes'])
    
    print(f"Files with fewest genes:")
    for info in file_info_sorted[:5]:
        print(f"  {info['filename']}: {info['n_genes']} genes, {info['n_cells']} cells")
    
    print(f"\nFiles with most genes:")
    for info in file_info_sorted[-5:]:
        print(f"  {info['filename']}: {info['n_genes']} genes, {info['n_cells']} cells")
    
    # Find files missing many common genes
    print(f"\nFiles missing many common genes (if any):")
    for info in file_info:
        missing_common = len(common_genes) - len(info['gene_set'].intersection(common_genes))
        if missing_common > 0:
            print(f"  {info['filename']}: missing {missing_common} common genes")
    
    # Save detailed results to JSON
    results = {
        'summary': {
            'total_files': len(all_gene_sets),
            'total_unique_genes': len(all_genes),
            'common_genes_all_files': len(common_genes),
            'genes_in_90_percent': len(frequent_genes),
            'genes_in_50_percent': len(common_50_genes),
            'min_genes_per_file': min(gene_counts),
            'max_genes_per_file': max(gene_counts),
            'mean_genes_per_file': sum(gene_counts) / len(gene_counts)
        },
        'file_details': [
            {
                'filename': info['filename'],
                'n_genes': info['n_genes'],
                'n_cells': info['n_cells']
            }
            for info in file_info
        ],
        'common_genes': sorted(list(common_genes)),
        'frequent_genes_90_percent': sorted(frequent_genes),
        'gene_frequency_distribution': dict(freq_distribution)
    }
    
    results_path = Path(converted_data_path) / "gene_overlap_analysis.json"
    with open(results_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\nDetailed results saved to: {results_path}")
    
    # Create unified h5ad files with only common genes
    create_unified_h5ad_files(converted_data_path, h5ad_files, common_genes)
    
    return results

def create_unified_h5ad_files(converted_data_path, h5ad_files, common_genes):
    """Create unified h5ad files with only common genes, sorted"""
    print(f"\n=== Creating Unified H5AD Files ===")
    
    # Create output directory
    unified_dir = Path(converted_data_path) / "h5ads_unified_genes"
    unified_dir.mkdir(exist_ok=True)
    
    # Sort common genes for consistency
    sorted_common_genes = sorted(list(common_genes))
    print(f"Using {len(sorted_common_genes)} common genes, sorted alphabetically")
    
    # Process each h5ad file
    for i, h5ad_file in enumerate(h5ad_files, 1):
        print(f"  Processing {h5ad_file.name} ({i}/{len(h5ad_files)})...")
        
        try:
            # Load the original h5ad file
            adata = ad.read_h5ad(h5ad_file)
            
            # Filter to only common genes
            gene_mask = adata.var.index.isin(common_genes)
            adata_filtered = adata[:, gene_mask].copy()
            
            # Reorder genes to match sorted order
            # Convert gene names to strings to avoid numpy string type issues
            current_gene_names = [str(gene) for gene in adata_filtered.var.index]
            sorted_common_genes_str = [str(gene) for gene in sorted_common_genes]
            
            # Verify that we have exactly the common genes (no more, no less)
            current_gene_set = set(current_gene_names)
            common_gene_set = set(sorted_common_genes_str)
            
            if current_gene_set != common_gene_set:
                missing_genes = common_gene_set - current_gene_set
                extra_genes = current_gene_set - common_gene_set
                print(f"    ERROR: Gene set mismatch for {h5ad_file.name}")
                print(f"    Missing {len(missing_genes)} common genes: {list(missing_genes)[:10]}")
                print(f"    Has {len(extra_genes)} extra genes: {list(extra_genes)[:10]}")
                print(f"    This file cannot be included in unified dataset")
                sys.exit(1)
            
            # Create reordering indices to match sorted gene order
            gene_order_map = {gene: i for i, gene in enumerate(sorted_common_genes_str)}
            reorder_indices = [gene_order_map[gene] for gene in current_gene_names]
            
            # Reorder the filtered data to match sorted gene order
            adata_filtered = adata_filtered[:, reorder_indices].copy()
            
            # Update gene names to ensure they're strings and in correct order
            adata_filtered.var.index = sorted_common_genes_str
            
            # Save unified h5ad file
            unified_path = unified_dir / h5ad_file.name
            adata_filtered.write_h5ad(unified_path)
            
            print(f"    Saved: {adata_filtered.n_obs} cells × {adata_filtered.n_vars} genes")
            
            # Verify the saved file has correct gene count
            if adata_filtered.n_vars != len(sorted_common_genes):
                print(f"    ERROR: Expected {len(sorted_common_genes)} genes, got {adata_filtered.n_vars}")
                sys.exit(1)
                
        except Exception as e:
            print(f"    Error processing {h5ad_file.name}: {e}")
            sys.exit(1)
    
    print(f"\n✓ Created {len(h5ad_files)} unified h5ad files in: {unified_dir}")
    print(f"  Each file contains {len(sorted_common_genes)} common genes in sorted order")
    
    # Save the list of common genes for reference
    genes_list_path = unified_dir / "common_genes_list.txt"
    with open(genes_list_path, 'w') as f:
        for gene in sorted_common_genes:
            f.write(f"{gene}\n")
    
    print(f"  Common genes list saved to: {genes_list_path}")

def main():
    parser = argparse.ArgumentParser(description="Analyze gene overlap across h5ad files")
    parser.add_argument("converted_data_path", type=str, help="Path to converted data directory containing data/ folder with h5ad files")
    
    args = parser.parse_args()
    
    converted_data_path = Path(args.converted_data_path)
    
    if not converted_data_path.exists():
        print(f"Error: {converted_data_path} not found")
        sys.exit(1)
    
    analyze_gene_overlap(converted_data_path)

if __name__ == "__main__":
    main()
