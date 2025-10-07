#!/usr/bin/env python3
"""
EDA script to analyze CSV files in figshare/24079362 and assess convertibility to INSITE schema format.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json

def main():
    """Main EDA function to analyze all CSV files."""
    # Get all CSV files in current directory
    csv_files = list(Path('.').glob('*.csv'))
    
    if not csv_files:
        print("No CSV files found in current directory")
        return
    
    print(f"Found {len(csv_files)} CSV files: {[f.name for f in csv_files]}")
    
    all_analyses = []
    
    for csv_file in sorted(csv_files):
        analysis = analyze_csv_file(csv_file)
        all_analyses.append(analysis)
    
    # Summary analysis
    print("\n" + "="*60)
    print("SUMMARY ANALYSIS")
    print("="*60)
    
    # Compare file structures
    compare_file_structures(all_analyses)
    
    # Save detailed results
    save_analysis_results(all_analyses)

def analyze_csv_file(csv_path):
    """Analyze a single CSV file in detail."""
    print(f"\n{'='*50}")
    print(f"ANALYZING: {csv_path.name}")
    print(f"{'='*50}")
    
    try:
        # Load and get basic info
        df = pd.read_csv(csv_path)
        print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]:,} columns")
        
        analysis = {
            'filename': csv_path.name,
            'shape': df.shape,
            'columns': list(df.columns),
            'dtypes': df.dtypes.astype(str).to_dict()
        }
        
        # Column analysis (show first 10 columns)
        print(f"\nCOLUMNS ({len(df.columns)} total, showing first 10):")
        for i, col in enumerate(df.columns[:10]):
            dtype = df[col].dtype
            non_null = df[col].count()
            unique_vals = df[col].nunique()
            print(f"  {i+1:2d}. {col:<30} | {str(dtype):<10} | {non_null:>6,} non-null | {unique_vals:>6,} unique")
        
        if len(df.columns) > 10:
            print(f"  ... and {len(df.columns) - 10} more columns")
        
        # Data type breakdown
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        object_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        print(f"\nDATA TYPES:")
        print(f"  Numeric columns: {len(numeric_cols)}")
        print(f"  Object/String columns: {len(object_cols)}")
        
        analysis['numeric_columns'] = numeric_cols
        analysis['object_columns'] = object_cols
        
        # Sample the data (just show structure, not full content)
        print(f"\nFIRST 2 ROWS (sample):")
        print(df.head(2))
        
        # Missing values
        missing = df.isnull().sum()
        if missing.sum() > 0:
            print(f"\nMISSING VALUES:")
            for col, count in missing[missing > 0].items():
                pct = (count / len(df)) * 100
                print(f"  {col}: {count:,} ({pct:.1f}%)")
        else:
            print(f"\nNo missing values found")
        
        analysis['missing_values'] = missing.to_dict()
        
        # Analyze numeric data if present (sample to avoid memory issues)
        if numeric_cols:
            print(f"\nNUMERIC DATA SUMMARY (first 5 columns):")
            sample_cols = numeric_cols[:5]
            numeric_summary = df[sample_cols].describe()
            print(numeric_summary)
            
            # Only compute summary for a sample of columns to avoid memory issues
            sample_size = min(100, len(numeric_cols))
            sample_numeric_cols = numeric_cols[:sample_size]
            analysis['numeric_summary'] = df[sample_numeric_cols].describe().to_dict()
        
        # Analyze categorical data
        if object_cols:
            print(f"\nCATEGORICAL DATA ANALYSIS:")
            for col in object_cols[:3]:  # Limit to first 3 to avoid too much output
                unique_vals = df[col].value_counts()
                print(f"\n  {col} (top 5 values):")
                print(unique_vals.head(5))
                
                if col not in analysis:
                    analysis[col + '_value_counts'] = unique_vals.head(10).to_dict()
        
        # Look for potential identifiers
        potential_ids = []
        for col in df.columns:
            if df[col].nunique() == len(df) and df[col].count() == len(df):
                potential_ids.append(col)
        
        if potential_ids:
            print(f"\nPOTENTIAL ID COLUMNS: {potential_ids}")
        
        analysis['potential_id_columns'] = potential_ids
        
        # Check if this could be expression data (genes × cells or cells × genes)
        expression_analysis = analyze_expression_potential(df)
        analysis['expression_analysis'] = expression_analysis
        print(f"\nEXPRESSION DATA ANALYSIS:")
        for key, value in expression_analysis.items():
            print(f"  {key}: {value}")
        
        return analysis
        
    except Exception as e:
        print(f"ERROR analyzing {csv_path.name}: {e}")
        return {'filename': csv_path.name, 'error': str(e)}

def analyze_expression_potential(df):
    """Analyze if this could be gene expression data."""
    analysis = {}
    
    # Basic metrics
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    analysis['numeric_column_count'] = len(numeric_cols)
    analysis['total_column_count'] = len(df.columns)
    analysis['numeric_ratio'] = len(numeric_cols) / len(df.columns) if len(df.columns) > 0 else 0
    
    if len(numeric_cols) > 0:
        numeric_data = df[numeric_cols]
        
        # Value range analysis
        analysis['min_value'] = float(numeric_data.min().min())
        analysis['max_value'] = float(numeric_data.max().max())
        analysis['mean_value'] = float(numeric_data.mean().mean())
        
        # Check for typical expression data patterns
        # Raw counts: usually integers, range 0-10000+
        # Log-transformed: usually floats, range 0-15
        # Normalized: usually floats, range 0-1 or -3 to 3
        
        all_integers = all(numeric_data.dtypes.apply(lambda x: np.issubdtype(x, np.integer)))
        analysis['all_integers'] = all_integers
        analysis['likely_raw_counts'] = all_integers and analysis['max_value'] > 50
        analysis['likely_log_transformed'] = analysis['max_value'] < 20 and analysis['min_value'] >= 0
        analysis['likely_normalized'] = analysis['max_value'] <= 1.0 or (analysis['min_value'] < 0 and analysis['max_value'] < 10)
        
        # Sparsity (common in single-cell data) - sample to avoid memory issues
        sample_size = min(1000, len(numeric_cols))
        sample_data = numeric_data.iloc[:, :sample_size]
        zero_ratio = (sample_data == 0).sum().sum() / (sample_data.shape[0] * sample_data.shape[1])
        analysis['zero_ratio'] = float(zero_ratio)
        analysis['is_sparse'] = zero_ratio > 0.5
    
    # Check for gene-like names in columns or index
    gene_like_columns = check_gene_like_names(df.columns.tolist())
    analysis['gene_like_column_count'] = len(gene_like_columns)
    analysis['gene_like_columns'] = gene_like_columns[:10]  # First 10 examples
    
    # Check for gene-like names in first column (might be row names)
    if len(df.columns) > 0:
        first_col_values = df.iloc[:100, 0].astype(str).tolist()  # Sample first 100 rows
        gene_like_rows = check_gene_like_names(first_col_values)
        analysis['gene_like_row_count'] = len(gene_like_rows)
        analysis['gene_like_rows'] = gene_like_rows[:10]  # First 10 examples
    
    return analysis

def check_gene_like_names(names):
    """Check which names look like gene symbols."""
    gene_like = []
    for name in names:
        name_str = str(name).strip()
        # Common gene name patterns: uppercase letters, numbers, hyphens
        # Examples: TP53, BRCA1, CD4, IL-2, etc.
        if (len(name_str) >= 2 and 
            name_str.replace('-', '').replace('_', '').isalnum() and
            any(c.isupper() for c in name_str) and
            not name_str.isdigit()):
            gene_like.append(name_str)
    return gene_like

def compare_file_structures(analyses):
    """Compare structures across all files."""
    print(f"\nFILE STRUCTURE COMPARISON:")
    
    # Compare shapes
    print(f"\nFile shapes:")
    for analysis in analyses:
        if 'shape' in analysis:
            print(f"  {analysis['filename']}: {analysis['shape'][0]:,} × {analysis['shape'][1]:,}")
    
    # Compare column counts
    column_counts = [len(a.get('columns', [])) for a in analyses if 'columns' in a]
    if column_counts:
        print(f"\nColumn counts: min={min(column_counts)}, max={max(column_counts)}, mean={np.mean(column_counts):.1f}")
    
    # Check if files have similar structures
    if len(analyses) > 1:
        first_cols = set(analyses[0].get('columns', []))
        common_columns = first_cols.copy()
        for analysis in analyses[1:]:
            if 'columns' in analysis:
                common_columns &= set(analysis['columns'])
        
        print(f"\nCommon columns across all files ({len(common_columns)}):")
        for col in sorted(common_columns):
            print(f"  {col}")
        
        if len(common_columns) == 0:
            print("  No common columns found - files have different structures")

def save_analysis_results(analyses):
    """Save detailed analysis results to JSON."""
    output_file = 'eda_analysis_results.json'
    
    # Convert numpy types to native Python types for JSON serialization
    def convert_numpy_types(obj):
        if isinstance(obj, np.integer):
            return int(obj)
        elif isinstance(obj, np.floating):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        elif isinstance(obj, dict):
            return {key: convert_numpy_types(value) for key, value in obj.items()}
        elif isinstance(obj, list):
            return [convert_numpy_types(item) for item in obj]
        else:
            return obj
    
    clean_analyses = convert_numpy_types(analyses)
    
    with open(output_file, 'w') as f:
        json.dump(clean_analyses, f, indent=2)
    
    print(f"\nDetailed analysis results saved to: {output_file}")

if __name__ == "__main__":
    main()
