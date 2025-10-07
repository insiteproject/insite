#!/usr/bin/env python3
"""
EDA script to analyze RDS file for schema compatibility.
Examines the structure and metadata of SM_malaria_res2.rds to determine
if it can be converted to the INSITE datasets schema format.
"""

import sys
from pathlib import Path
import json
import pandas as pd
import numpy as np

# Add the parent directory to path to import existing utilities
sys.path.append(str(Path(__file__).parent.parent.parent))

try:
    from rpy2.robjects import r
    from rpy2.robjects.packages import importr
    
    # Import R packages
    base = importr('base')
    utils = importr('utils')
    
    # Try to import SingleCellExperiment - it might not be available
    try:
        sce = importr('SingleCellExperiment')
        SCE_AVAILABLE = True
    except Exception as e:
        print(f"Warning: SingleCellExperiment not available: {e}")
        SCE_AVAILABLE = False
        
except ImportError as e:
    print(f"Error: rpy2 not available: {e}")
    print("Please install rpy2: pip install rpy2")
    sys.exit(1)


def load_rds_file(file_path):
    """Load RDS file using R."""
    try:
        print(f"Loading RDS file: {file_path}")
        r_obj = r.readRDS(str(file_path))
        return r_obj
    except Exception as e:
        print(f"Error loading RDS file: {e}")
        return None


def analyze_r_object_structure(r_obj):
    """Analyze the structure of an R object."""
    print("\n=== R Object Structure Analysis ===")
    
    # Get object class
    try:
        obj_class = list(r('class')(r_obj))
        print(f"Object class: {obj_class}")
    except Exception as e:
        print(f"Could not determine object class: {e}")
        obj_class = ["unknown"]
    
    # Get object names/attributes
    try:
        obj_names = list(r.names(r_obj))
        print(f"Object names/slots: {obj_names}")
    except Exception as e:
        print(f"Could not get object names: {e}")
        obj_names = []
    
    # Try to get dimensions if it's a matrix-like object
    try:
        dims = list(r.dim(r_obj))
        print(f"Dimensions: {dims}")
    except Exception as e:
        print(f"No dimensions available: {e}")
        dims = None
    
    # Try to get length
    try:
        length = r.length(r_obj)[0]
        print(f"Length: {length}")
    except Exception as e:
        print(f"Could not get length: {e}")
        length = None
    
    return {
        'class': obj_class,
        'names': obj_names,
        'dimensions': dims,
        'length': length
    }


def analyze_seurat_object(r_obj):
    """Analyze Seurat object."""
    print("\n=== Seurat Object Analysis ===")
    
    try:
        # Check if it's a Seurat object
        is_seurat = r('inherits')(r_obj, 'Seurat')[0]
        if not is_seurat:
            print("Object is not a Seurat object")
            return None
        
        print("Object is a Seurat object!")
        
        # Get basic Seurat info
        n_cells = r('ncol')(r_obj)[0]
        n_genes = r('nrow')(r_obj)[0]
        print(f"Number of cells: {n_cells}")
        print(f"Number of genes: {n_genes}")
        
        # Get assay names
        try:
            assay_names = list(r('names')(r_obj))
            print(f"Available assays/slots: {assay_names}")
        except Exception as e:
            print(f"Could not get assay names: {e}")
            assay_names = []
        
        # Get cell metadata (meta.data)
        try:
            metadata = r(f'{r_obj.r_repr()}@meta.data')
            metadata_names = list(r.names(metadata))
            print(f"Cell metadata columns: {metadata_names}")
        except Exception as e:
            print(f"Could not get cell metadata: {e}")
            metadata_names = []
        
        # Get gene names from RNA assay
        try:
            gene_names = list(r('rownames')(r_obj))
            print(f"First 10 gene names: {gene_names[:10]}")
            print(f"Last 10 gene names: {gene_names[-10:]}")
        except Exception as e:
            print(f"Could not get gene names: {e}")
            gene_names = []
        
        # Get cell IDs
        try:
            cell_ids = list(r('colnames')(r_obj))
            print(f"First 10 cell IDs: {cell_ids[:10]}")
            print(f"Last 10 cell IDs: {cell_ids[-10:]}")
        except Exception as e:
            print(f"Could not get cell IDs: {e}")
            cell_ids = []
        
        return {
            'is_seurat': True,
            'n_cells': n_cells,
            'n_genes': n_genes,
            'assay_names': assay_names,
            'cell_metadata_columns': metadata_names,
            'gene_names': gene_names,
            'cell_ids': cell_ids
        }
        
    except Exception as e:
        print(f"Error analyzing Seurat object: {e}")
        return None


def analyze_sce_object(r_obj):
    """Analyze SingleCellExperiment object if available."""
    if not SCE_AVAILABLE:
        print("SingleCellExperiment not available, skipping SCE analysis")
        return None
    
    print("\n=== SingleCellExperiment Analysis ===")
    
    try:
        # Check if it's actually an SCE object
        is_sce = r('inherits')(r_obj, 'SingleCellExperiment')[0]
        if not is_sce:
            print("Object is not a SingleCellExperiment")
            return None
        
        print("Object is a SingleCellExperiment!")
        
        # Get basic SCE info
        n_cells = r('ncol')(r_obj)[0]
        n_genes = r('nrow')(r_obj)[0]
        print(f"Number of cells: {n_cells}")
        print(f"Number of genes: {n_genes}")
        
        # Get assay names
        try:
            assay_names = list(r('assayNames')(r_obj))
            print(f"Assay names: {assay_names}")
        except Exception as e:
            print(f"Could not get assay names: {e}")
            assay_names = []
        
        # Get column data (cell metadata)
        try:
            coldata = r('colData')(r_obj)
            coldata_names = list(r.names(coldata))
            print(f"Cell metadata columns: {coldata_names}")
        except Exception as e:
            print(f"Could not get cell metadata: {e}")
            coldata_names = []
        
        # Get row data (gene metadata)
        try:
            rowdata = r('rowData')(r_obj)
            rowdata_names = list(r.names(rowdata))
            print(f"Gene metadata columns: {rowdata_names}")
        except Exception as e:
            print(f"Could not get gene metadata: {e}")
            rowdata_names = []
        
        # Get gene names
        try:
            gene_names = list(r('rownames')(r_obj))
            print(f"First 10 gene names: {gene_names[:10]}")
            print(f"Last 10 gene names: {gene_names[-10:]}")
        except Exception as e:
            print(f"Could not get gene names: {e}")
            gene_names = []
        
        # Get cell IDs
        try:
            cell_ids = list(r('colnames')(r_obj))
            print(f"First 10 cell IDs: {cell_ids[:10]}")
            print(f"Last 10 cell IDs: {cell_ids[-10:]}")
        except Exception as e:
            print(f"Could not get cell IDs: {e}")
            cell_ids = []
        
        return {
            'is_sce': True,
            'n_cells': n_cells,
            'n_genes': n_genes,
            'assay_names': assay_names,
            'cell_metadata_columns': coldata_names,
            'gene_metadata_columns': rowdata_names,
            'gene_names': gene_names,
            'cell_ids': cell_ids
        }
        
    except Exception as e:
        print(f"Error analyzing SCE object: {e}")
        return None


def explore_cell_metadata(r_obj, obj_info):
    """Actually explore the cell metadata values, not just column names."""
    if not obj_info:
        print("\n=== Cell Metadata Exploration ===")
        print("Cannot explore metadata - no object info available")
        return None
    
    print("\n=== Cell Metadata Exploration ===")
    
    cell_metadata_columns = obj_info.get('cell_metadata_columns', [])
    if not cell_metadata_columns:
        print("No cell metadata columns found")
        return None
    
    metadata_exploration = {}
    
    try:
        # Handle both SCE and Seurat objects
        if obj_info.get('is_sce'):
            # SingleCellExperiment object
            coldata = r('colData')(r_obj)
            accessor_template = f'colData({r_obj.r_repr()})${{}}'
        elif obj_info.get('is_seurat'):
            # Seurat object
            coldata = r(f'{r_obj.r_repr()}@meta.data')
            accessor_template = f'{r_obj.r_repr()}@meta.data${{}}'
        else:
            print("Unknown object type for metadata exploration")
            return None
        
        for col_name in cell_metadata_columns:
            print(f"\n--- Column: {col_name} ---")
            try:
                # Get the column values
                col_values = list(r(accessor_template.format(col_name)))
                
                # Convert to pandas Series for easier analysis
                series = pd.Series(col_values)
                
                # Basic stats
                print(f"  Type: {series.dtype}")
                print(f"  Non-null count: {series.count()}")
                print(f"  Null count: {series.isnull().sum()}")
                
                if series.dtype == 'object' or pd.api.types.is_categorical_dtype(series):
                    # Categorical data
                    value_counts = series.value_counts()
                    print(f"  Unique values: {len(value_counts)}")
                    print(f"  Top 10 values:")
                    for val, count in value_counts.head(10).items():
                        print(f"    {val}: {count}")
                    
                    metadata_exploration[col_name] = {
                        'type': 'categorical',
                        'unique_count': len(value_counts),
                        'top_values': dict(value_counts.head(10)),
                        'all_values': list(value_counts.index) if len(value_counts) <= 50 else list(value_counts.head(50).index)
                    }
                    
                else:
                    # Numeric data
                    print(f"  Min: {series.min()}")
                    print(f"  Max: {series.max()}")
                    print(f"  Mean: {series.mean():.3f}")
                    print(f"  Median: {series.median():.3f}")
                    
                    metadata_exploration[col_name] = {
                        'type': 'numeric',
                        'min': float(series.min()),
                        'max': float(series.max()),
                        'mean': float(series.mean()),
                        'median': float(series.median())
                    }
                    
            except Exception as e:
                print(f"  Error exploring column {col_name}: {e}")
                metadata_exploration[col_name] = {'type': 'error', 'error': str(e)}
                
    except Exception as e:
        print(f"Error accessing metadata: {e}")
        return None
    
    return metadata_exploration


def analyze_schema_compatibility(obj_info, metadata_exploration):
    """Analyze schema compatibility based on actual data exploration."""
    if not obj_info:
        print("\n=== Schema Compatibility Analysis ===")
        print("Cannot analyze schema compatibility - no object info available")
        return None
    
    print("\n=== Schema Compatibility Analysis ===")
    
    # Check data quality first
    print(f"Data quality assessment:")
    print(f"  Cell count: {obj_info.get('n_cells', 0)} (minimum required: 1)")
    print(f"  Gene count: {obj_info.get('n_genes', 0)} (typical: ~20,000)")
    
    # Assess basic convertibility
    convertible = True
    issues = []
    warnings = []
    
    if obj_info.get('n_cells', 0) < 1:
        convertible = False
        issues.append("No cells found")
    
    if obj_info.get('n_genes', 0) < 100:
        convertible = False
        issues.append("Too few genes (< 100)")
    elif obj_info.get('n_genes', 0) < 1000:
        warnings.append(f"Low gene count ({obj_info.get('n_genes', 0)}) - may be filtered data")
    
    if not obj_info.get('assay_names') and not obj_info.get('is_seurat'):
        convertible = False
        issues.append("No expression assays found")
    
    # Analyze what we actually found in the metadata
    print(f"\nMetadata analysis:")
    if metadata_exploration:
        print(f"  Found {len(metadata_exploration)} metadata columns")
        for col_name, col_info in metadata_exploration.items():
            if col_info.get('type') == 'categorical':
                print(f"  {col_name}: {col_info['unique_count']} unique values")
                if col_info['unique_count'] <= 10:
                    print(f"    Values: {list(col_info['top_values'].keys())}")
            elif col_info.get('type') == 'numeric':
                print(f"  {col_name}: numeric ({col_info['min']:.2f} to {col_info['max']:.2f})")
    else:
        print("  No metadata exploration available")
    
    print(f"\nConvertibility assessment:")
    print(f"  Convertible: {'Yes' if convertible else 'No'}")
    if issues:
        print(f"  Issues: {', '.join(issues)}")
    if warnings:
        print(f"  Warnings: {', '.join(warnings)}")
    
    # Provide guidance on next steps
    print(f"\nNext steps for conversion:")
    if convertible:
        if obj_info.get('is_seurat'):
            print("  1. Convert Seurat object to AnnData format")
            print("  2. Map metadata columns to schema fields based on actual values")
            print("  3. Create conversion script (may need Seurat-specific handling)")
        else:
            print("  1. Map metadata columns to schema fields based on actual values")
            print("  2. Create conversion script using existing convert_to_schema.py as template")
        print("  3. Handle any missing required schema fields with defaults")
    else:
        print("  Fix the identified issues before attempting conversion")
    
    return {
        'convertible': convertible,
        'issues': issues,
        'warnings': warnings,
        'cell_count': obj_info.get('n_cells', 0),
        'gene_count': obj_info.get('n_genes', 0),
        'metadata_columns': len(metadata_exploration) if metadata_exploration else 0,
        'object_type': 'seurat' if obj_info.get('is_seurat') else 'sce' if obj_info.get('is_sce') else 'unknown'
    }


def save_analysis_results(results, output_path):
    """Save analysis results to JSON file."""
    try:
        with open(output_path, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        print(f"\nAnalysis results saved to: {output_path}")
    except Exception as e:
        print(f"Error saving results: {e}")


def main():
    """Main analysis function."""
    # Define file path - check both relative to current dir and absolute from project root
    script_dir = Path(__file__).parent
    rds_file = script_dir / "SM_malaria_res2.rds"
    
    # If not found relative to script, try absolute path from project root
    if not rds_file.exists():
        rds_file = Path("data/figshare/22697011/SM_malaria_res2.rds")
    
    if not rds_file.exists():
        print(f"Error: RDS file not found at {rds_file}")
        print(f"Also checked: {script_dir / 'SM_malaria_res2.rds'}")
        return
    
    print(f"Analyzing RDS file: {rds_file}")
    print("=" * 60)
    
    # Load RDS file
    r_obj = load_rds_file(rds_file)
    if r_obj is None:
        print("Failed to load RDS file")
        return
    
    # Analyze structure
    structure_info = analyze_r_object_structure(r_obj)
    
    # Try to analyze as Seurat first, then SCE
    seurat_info = analyze_seurat_object(r_obj)
    sce_info = analyze_sce_object(r_obj) if not seurat_info else None
    
    # Use whichever object type was successfully identified
    obj_info = seurat_info or sce_info
    
    # Explore actual metadata values
    metadata_exploration = explore_cell_metadata(r_obj, obj_info)
    
    # Analyze schema compatibility based on real data
    schema_analysis = analyze_schema_compatibility(obj_info, metadata_exploration)
    
    # Compile results
    results = {
        'file_path': str(rds_file),
        'structure_info': structure_info,
        'seurat_info': seurat_info,
        'sce_info': sce_info,
        'metadata_exploration': metadata_exploration,
        'schema_analysis': schema_analysis,
        'analysis_timestamp': pd.Timestamp.now().isoformat()
    }
    
    # Save results
    output_file = rds_file.parent / "eda_analysis_results.json"
    save_analysis_results(results, output_file)
    
    print("\n" + "=" * 60)
    print("Analysis complete!")
    
    if schema_analysis and schema_analysis.get('convertible'):
        print("✅ This RDS file appears to be convertible to the schema format!")
    else:
        print("❌ This RDS file may have issues for schema conversion.")
        if schema_analysis and schema_analysis.get('issues'):
            print(f"Issues: {', '.join(schema_analysis['issues'])}")


if __name__ == "__main__":
    main()
