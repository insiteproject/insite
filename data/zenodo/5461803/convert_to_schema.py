#!/usr/bin/env python3
"""
Script to convert CD4 and CD8 dataset files to the schema format
"""

import os
import json
import traceback
import sys
from pathlib import Path
import pandas as pd
import numpy as np
import anndata as ad
from rpy2.robjects import r
from rpy2.robjects.packages import importr
from rpy2.robjects import pandas2ri
from rpy2.robjects.conversion import localconverter
import scipy.sparse as sp

# Configuration parameters
MIN_VALID_GENES = 100  # Minimum number of valid genes required to proceed

# Import R packages
base = importr('base')
utils = importr('utils')
sce = importr('SingleCellExperiment')

class HugoGeneDatabase:
    """Class to handle HUGO gene database operations including Ensembl ID mapping"""
    
    def __init__(self, hugo_file_path="hugo_genes.json"):
        self.hugo_file_path = Path(hugo_file_path)
        self.symbols = set()
        self.ensembl_to_symbol = {}  # Maps Ensembl IDs to HUGO symbols
        self.symbol_to_ensembl = {}  # Maps HUGO symbols to Ensembl IDs
        self.entrez_to_symbol = {}   # Maps Entrez IDs to HUGO symbols
        self.symbol_to_entrez = {}   # Maps HUGO symbols to Entrez IDs
        self._load_database()
    
    def _load_database(self):
        """Load HUGO gene database from JSON file"""
        if not self.hugo_file_path.exists():
            print(f"ERROR: {self.hugo_file_path} not found")
            sys.exit(1)
        
        try:
            with open(self.hugo_file_path, 'r') as f:
                hugo_data = json.load(f)
            
            # Extract gene symbols and mappings from the response.docs structure
            if 'response' in hugo_data and 'docs' in hugo_data['response']:
                for doc in hugo_data['response']['docs']:
                    current_symbol = None
                    
                    # Add current symbol
                    if 'symbol' in doc:
                        current_symbol = doc['symbol']
                        self.symbols.add(current_symbol)
                    
                    # Add previous symbols (aliases)
                    if 'prev_symbol' in doc and doc['prev_symbol']:
                        if isinstance(doc['prev_symbol'], list):
                            for prev_sym in doc['prev_symbol']:
                                self.symbols.add(prev_sym)
                        else:
                            self.symbols.add(doc['prev_symbol'])
                    
                    # Add alias symbols
                    if 'alias_symbol' in doc and doc['alias_symbol']:
                        if isinstance(doc['alias_symbol'], list):
                            for alias_sym in doc['alias_symbol']:
                                self.symbols.add(alias_sym)
                        else:
                            self.symbols.add(doc['alias_symbol'])
                    
                    # Map Ensembl IDs to HUGO symbols
                    if current_symbol and 'ensembl_gene_id' in doc and doc['ensembl_gene_id']:
                        ensembl_id = doc['ensembl_gene_id']
                        if isinstance(ensembl_id, list):
                            for eid in ensembl_id:
                                self.ensembl_to_symbol[eid] = current_symbol
                                self.symbol_to_ensembl[current_symbol] = eid
                        else:
                            self.ensembl_to_symbol[ensembl_id] = current_symbol
                            self.symbol_to_ensembl[current_symbol] = ensembl_id
                    
                    # Map Entrez IDs to HUGO symbols
                    if current_symbol and 'entrez_id' in doc and doc['entrez_id']:
                        entrez_id = doc['entrez_id']
                        if isinstance(entrez_id, list):
                            for eid in entrez_id:
                                self.entrez_to_symbol[str(eid)] = current_symbol
                                self.symbol_to_entrez[current_symbol] = str(eid)
                        else:
                            self.entrez_to_symbol[str(entrez_id)] = current_symbol
                            self.symbol_to_entrez[current_symbol] = str(entrez_id)
            
            print(f"Loaded {len(self.symbols)} HUGO gene symbols (including previous and alias symbols)")
            print(f"Loaded {len(self.ensembl_to_symbol)} Ensembl ID to HUGO symbol mappings")
            print(f"Loaded {len(self.entrez_to_symbol)} Entrez ID to HUGO symbol mappings")
            
            # Check for overlaps between ID types
            ensembl_ids = set(self.ensembl_to_symbol.keys())
            entrez_ids = set(self.entrez_to_symbol.keys())
            overlap_ensembl_entrez = ensembl_ids.intersection(entrez_ids)
            if overlap_ensembl_entrez:
                print(f"WARNING: Found {len(overlap_ensembl_entrez)} overlapping IDs between Ensembl and Entrez")
        
        except Exception as e:
            print(f"ERROR: Failed to load {self.hugo_file_path}: {e}")
            sys.exit(1)
    
    def is_valid_symbol(self, gene_name):
        """Check if a gene name is a valid HUGO symbol"""
        return gene_name in self.symbols
    
    def is_ensembl_id(self, gene_name):
        """Check if a gene name is an Ensembl ID"""
        return gene_name.startswith('ENSG')
    
    def ensembl_to_hugo(self, ensembl_id):
        """Convert Ensembl ID to HUGO symbol"""
        return self.ensembl_to_symbol.get(ensembl_id)
    
    def entrez_to_hugo(self, entrez_id):
        """Convert Entrez ID to HUGO symbol"""
        return self.entrez_to_symbol.get(str(entrez_id))
    
    def is_entrez_id(self, gene_name):
        """Check if a gene name is an Entrez ID (numeric)"""
        return gene_name.isdigit()
    
    def standardize_gene_name(self, gene_name):
        """Standardize a gene name to HUGO symbol"""
        # If it's already a valid HUGO symbol, return as-is
        if self.is_valid_symbol(gene_name):
            return gene_name
        
        # If it's an Ensembl ID, try to convert to HUGO symbol
        if self.is_ensembl_id(gene_name):
            hugo_symbol = self.ensembl_to_hugo(gene_name)
            if hugo_symbol:
                return hugo_symbol
            else:
                # Ensembl ID not found in mapping
                return None
        
        # If it's an Entrez ID, try to convert to HUGO symbol
        if self.is_entrez_id(gene_name):
            hugo_symbol = self.entrez_to_hugo(gene_name)
            if hugo_symbol:
                return hugo_symbol
            else:
                # Entrez ID not found in mapping
                return None
        
        # Gene name is not valid and not an Ensembl or Entrez ID
        return None
    
    def validate_and_standardize_genes(self, gene_names):
        """Validate and standardize a list of gene names"""
        valid_genes = []
        invalid_genes = []
        ensembl_converted = []
        entrez_converted = []
        
        for gene in gene_names:
            standardized = self.standardize_gene_name(gene)
            if standardized:
                valid_genes.append(standardized)
                if self.is_ensembl_id(gene):
                    ensembl_converted.append((gene, standardized))
                elif self.is_entrez_id(gene):
                    entrez_converted.append((gene, standardized))
            else:
                invalid_genes.append(gene)
        
        return valid_genes, invalid_genes, ensembl_converted, entrez_converted

def load_hugo_genes():
    """Load HUGO gene database - kept for backward compatibility"""
    hugo_db = HugoGeneDatabase()
    return hugo_db

def validate_gene_names(gene_names, hugo_db):
    """Validate and standardize gene names using HUGO database"""
    valid_genes, invalid_genes, ensembl_converted, entrez_converted = hugo_db.validate_and_standardize_genes(gene_names)
    
    if ensembl_converted:
        print(f"✓ Converted {len(ensembl_converted)} Ensembl IDs to HUGO symbols:")
        for ensembl_id, hugo_symbol in ensembl_converted[:10]:  # Show first 10
            print(f"  {ensembl_id} -> {hugo_symbol}")
        if len(ensembl_converted) > 10:
            print(f"  ... and {len(ensembl_converted) - 10} more")
    
    if entrez_converted:
        print(f"✓ Converted {len(entrez_converted)} Entrez IDs to HUGO symbols:")
        for entrez_id, hugo_symbol in entrez_converted[:10]:  # Show first 10
            print(f"  {entrez_id} -> {hugo_symbol}")
        if len(entrez_converted) > 10:
            print(f"  ... and {len(entrez_converted) - 10} more")
    
    if invalid_genes:
        print(f"WARNING: Found {len(invalid_genes)} gene names not in HUGO database:")
        for gene in invalid_genes[:20]:  # Show first 20
            print(f"  {gene}")
        if len(invalid_genes) > 20:
            print(f"  ... and {len(invalid_genes) - 20} more")
        print(f"Total genes checked: {len(gene_names)}")
        print(f"Invalid genes: {len(invalid_genes)}")
        print(f"Valid genes: {len(valid_genes)}")
        print(f"Ensembl conversions: {len(ensembl_converted)}")
        print(f"Entrez conversions: {len(entrez_converted)}")
        
        # Analyze patterns in invalid genes
        print(f"\nAnalyzing invalid gene patterns:")
        
        # Ensembl IDs that couldn't be converted
        ensembl_invalid = [g for g in invalid_genes if g.startswith('ENSG')]
        print(f"  Ensembl IDs not found in mapping: {len(ensembl_invalid)} (e.g., {ensembl_invalid[:5]})")
        
        # Genes with hyphens (often antisense or readthrough)
        hyphen_genes = [g for g in invalid_genes if '-' in g]
        print(f"  Genes with hyphens: {len(hyphen_genes)} (e.g., {hyphen_genes[:5]})")
        
        # Genes ending with numbers (often gene families)
        number_genes = [g for g in invalid_genes if g and g[-1].isdigit()]
        print(f"  Genes ending with numbers: {len(number_genes)} (e.g., {number_genes[:5]})")
        
        # Very short genes
        short_genes = [g for g in invalid_genes if len(g) <= 3]
        print(f"  Very short genes (≤3 chars): {len(short_genes)} (e.g., {short_genes[:5]})")
        
        # Genes starting with specific prefixes
        linc_genes = [g for g in invalid_genes if g.startswith('LINC')]
        print(f"  LINC genes: {len(linc_genes)} (e.g., {linc_genes[:3]})")
        
        mir_genes = [g for g in invalid_genes if g.startswith('MIR')]
        print(f"  MIR genes: {len(mir_genes)} (e.g., {mir_genes[:3]})")
        
        # Check if we have enough valid genes to proceed
        if len(valid_genes) < MIN_VALID_GENES:
            print(f"\nERROR: Only {len(valid_genes)} valid genes found, which is below the minimum threshold of {MIN_VALID_GENES}")
            print(f"Cannot proceed with h5ad creation - too few valid genes remaining")
            sys.exit(1)
        else:
            print(f"\n✓ Found {len(valid_genes)} valid genes (above minimum threshold of {MIN_VALID_GENES})")
            print(f"Proceeding with conversion using standardized gene names")
    else:
        print(f"✓ All {len(gene_names)} gene names validated against HUGO database")
    
    return valid_genes

def load_rds_file(file_path):
    """Load an RDS file using R and return as pandas DataFrame if possible"""
    try:
        # Load the RDS file
        r_data = base.readRDS(str(file_path))
        
        # Try to convert to pandas DataFrame
        try:
            with localconverter(pandas2ri.converter):
                df = pandas2ri.rpy2py(r_data)
            return df, r_data
        except:
            # If conversion fails, return the R object
            return None, r_data
            
    except Exception as e:
        print(f"Error loading RDS file: {e}")
        return None, None

def get_cell_ids_from_sce(r_obj):
    """Extract cell IDs from a SingleCellExperiment object"""
    try:
        # Try to get colnames (cell IDs) from the SCE object
        cell_ids = base.colnames(r_obj)
        if cell_ids:
            return list(cell_ids)
    except:
        pass
    
    return None

def get_expression_matrix_from_sce(r_obj):
    """Extract expression matrix from a SingleCellExperiment object"""
    try:
        # First check what assays are available
        assay_names = list(r['assayNames'](r_obj))
        print(f"  Available assays: {assay_names}")
        
        # Try to get the first available assay (usually the expression data)
        if len(assay_names) == 0:
            print("  No assays found in SCE object")
            return None, None, None
        
        # Use the first assay
        assay_name = assay_names[0]
        print(f"  Using assay: {assay_name}")
        
        counts = r['assay'](r_obj, assay_name)
        
        # Get gene names
        gene_names = list(base.rownames(r_obj))
        
        # Get cell names
        cell_names = list(base.colnames(r_obj))
        
        # Convert matrix to numpy array manually
        # First convert to R matrix if it's not already
        counts_matrix = base.as_matrix(counts)
        
        # Get dimensions
        nrows = int(base.nrow(counts_matrix)[0])
        ncols = int(base.ncol(counts_matrix)[0])
        
        # Convert to numpy array
        counts_array = np.array(counts_matrix).reshape((nrows, ncols))
        
        return counts_array, gene_names, cell_names
    except Exception as e:
        print(f"Error extracting expression matrix: {e}")
        traceback.print_exc()
        sys.exit(1)

def get_metadata_from_sce(r_obj):
    """Extract metadata from a SingleCellExperiment object"""
    try:
        # Get colData (cell metadata)
        col_data = r['colData'](r_obj)
        
        # Convert S4 object to regular R data frame first
        col_data_df = base.as_data_frame(col_data)
        
        # Convert to pandas DataFrame
        with localconverter(pandas2ri.converter):
            metadata_df = pandas2ri.rpy2py(col_data_df)
        
        # Get column names
        col_names = list(metadata_df.columns)
        print(f"  Available metadata columns: {col_names}")
        
        # Check for 'patient' column (case-insensitive)
        patient_col = None
        for col in col_names:
            if col.lower() == 'patient':
                patient_col = col
                break
        
        if patient_col is None:
            print(f"ERROR: 'patient' column not found in SCE metadata!")
            print(f"Available columns: {col_names}")
            print(f"Cannot proceed without patient information.")
            sys.exit(1)
        
        print(f"  Found patient column: '{patient_col}'")
        return metadata_df, patient_col
        
    except Exception as e:
        print(f"Error extracting metadata from SCE: {e}")
        traceback.print_exc()
        sys.exit(1)

def map_cancer_type_to_organ(cancer_type):
    """Map cancer type to organ"""
    cancer_to_organ = {
        'AML': 'bone-marrow',
        'BC': 'breast',
        'BCC': 'skin', 
        'BCL': 'blood',
        'BRCA': 'breast',
        'CHOL': 'liver',
        'CRC': 'colon',
        'ESCA': 'esophagus',
        'FTC': 'thyroid',
        'HCC': 'liver',
        'HNSCC': 'head-neck',
        'LC': 'lung',
        'LIHC': 'liver',
        'LUNG': 'lung',  # Add mapping for LUNG
        'MELA': 'skin',
        'Melanoma': 'skin',  # Add mapping for Melanoma
        'MM': 'blood',
        'NPC': 'nasopharynx',
        'OV': 'ovary',
        'PACA': 'pancreas',
        'RC': 'kidney',
        'SCC': 'skin',
        'STAD': 'stomach',
        'THCA': 'thyroid',
        'UCEC': 'uterus'
    }
    return cancer_to_organ[cancer_type]

def map_location_code_to_location(loc_code, cancer_type):
    """Map location code to full location string"""
    if loc_code == 'L':
        return 'lymph'
    elif loc_code == 'P':
        return 'blood'
    elif loc_code == 'T':
        organ = map_cancer_type_to_organ(cancer_type)
        return f"{organ}/tumor"
    elif loc_code == 'N':
        organ = map_cancer_type_to_organ(cancer_type)
        return organ
    else:
        raise ValueError(f"Unknown location code: {loc_code}")

def extract_cancer_type_from_filename(filename):
    """Extract cancer type from filename"""
    # Remove .sce.rds extension
    base_name = filename.replace('.sce.rds', '')
    # Split by dot and take first part
    cancer_type = base_name.split('.')[0]
    
    # Handle specific cases for BRCA studies that should map to BC
    if cancer_type == 'BRCA' and ('ElhamAzizi2018' in filename or 'PeterSavas2018' in filename or 'thisStudy' in filename):
        return 'BC'
    
    # Handle LC -> LUNG mapping
    if cancer_type == 'LC':
        return 'LUNG'
    
    # Handle LIHC -> HCC mapping
    if cancer_type == 'LIHC':
        return 'HCC'
    
    # Handle MELA -> Melanoma mapping
    if cancer_type == 'MELA':
        return 'Melanoma'
    
    return cancer_type

def create_anndata_from_sce(r_obj, cell_ids, output_path, hugo_db):
    """Create AnnData object from SingleCellExperiment and save as h5ad"""
    
    # Get expression matrix
    counts_array, gene_names, cell_names = get_expression_matrix_from_sce(r_obj)
    
    if counts_array is None:
        return None
    
    # Get metadata from SCE object
    metadata_df, patient_col = get_metadata_from_sce(r_obj)
    
    # Validate and standardize gene names using HUGO database
    standardized_genes = validate_gene_names(gene_names, hugo_db)
    
    # Filter to only valid genes and update gene names
    if len(standardized_genes) < len(gene_names):
        print(f"  Filtering from {len(gene_names)} to {len(standardized_genes)} valid genes")
        
        # Create mapping from original to standardized genes
        gene_mapping = {}
        for original_gene in gene_names:
            standardized = hugo_db.standardize_gene_name(original_gene)
            if standardized:
                gene_mapping[original_gene] = standardized
        
        # Create mask for valid genes
        valid_gene_mask = [gene in gene_mapping for gene in gene_names]
        
        # Filter expression matrix to only valid genes (genes are rows)
        counts_array = counts_array[valid_gene_mask, :]
        
        # Update gene names to standardized versions and sort them
        gene_names = sorted(standardized_genes)
        
        # Sort the expression matrix to match the sorted gene order
        # Create mapping from old standardized order to new sorted order
        old_to_new_order = {gene: i for i, gene in enumerate(sorted(standardized_genes))}
        gene_reorder_indices = [old_to_new_order[gene] for gene in standardized_genes]
        counts_array = counts_array[gene_reorder_indices, :]
    else:
        # Even when no filtering is needed, sort the genes for consistency
        gene_names = sorted(gene_names)
        
        # Sort the expression matrix to match the sorted gene order
        gene_sort_indices = sorted(range(len(gene_names)), key=lambda i: gene_names[i])
        counts_array = counts_array[gene_sort_indices, :]
        gene_names = [gene_names[i] for i in gene_sort_indices]
    
    # Ensure all gene names are regular Python strings (not numpy strings)
    gene_names = [str(gene) for gene in gene_names]
    cell_names = [str(cell) for cell in cell_names]
    
    # Create AnnData object
    # Note: AnnData expects cells as rows, genes as columns
    # But SCE has genes as rows, cells as columns, so we need to transpose
    adata = ad.AnnData(X=counts_array.T)
    
    # Set gene names (now standardized HUGO symbols)
    adata.var.index = gene_names
    adata.var['gene_id'] = gene_names
    adata.var['hugo_gene_symbol'] = gene_names  # Add HUGO gene symbol column
    
    # Set cell names
    adata.obs.index = cell_names
    adata.obs['cell_id'] = cell_names
    
    # Add patient information to obs
    adata.obs['patient'] = metadata_df[patient_col].values
    print(f"  Added patient column with {len(metadata_df[patient_col].unique())} unique patients")
    
    # Save as h5ad
    adata.write_h5ad(output_path)
    
    return adata

def explore_dataset_metadata_mismatch(rds_file, cell_type, metadata_df, dataset_cell_ids, cancer_type):
    """Explore why dataset and metadata don't match - similar to explore_hcc_qiming_ss2.py logic"""
    print(f"\n=== EXPLORING MISMATCH FOR {rds_file.name} ===")
    
    # Analyze metadata for this cancer type
    print(f"1. Analyzing {cancer_type} metadata...")
    cancer_meta = metadata_df[metadata_df['cancerType.old'] == cancer_type].copy()
    print(f"   Total {cancer_type} metadata rows: {len(cancer_meta)}")
    
    if len(cancer_meta) == 0:
        print(f"   ERROR: No metadata found for cancer type '{cancer_type}'")
        print(f"   Available cancer types: {sorted(metadata_df['cancerType.old'].unique())}")
        return
    
    # Check unique datasets in metadata
    print(f"   Unique datasets in {cancer_type} metadata: {sorted(cancer_meta['dataset'].unique())}")
    print(f"   Unique dataset.old values: {sorted(cancer_meta['dataset.old'].unique())}")
    
    # Extract study name from filename
    filename_parts = rds_file.name.replace('.sce.rds', '').split('.')
    if len(filename_parts) >= 2:
        filename_study_name = filename_parts[1]
    else:
        filename_study_name = "unknown"
    
    print(f"   Study name from filename: {filename_study_name}")
    
    # Search for study name patterns in metadata
    print(f"\n2. Searching for '{filename_study_name}' references...")
    
    # Search in dataset column
    study_datasets = cancer_meta[cancer_meta['dataset'].str.contains(filename_study_name, na=False, case=False)]
    print(f"   Rows with '{filename_study_name}' in dataset: {len(study_datasets)}")
    if len(study_datasets) > 0:
        print(f"   Sample dataset values: {study_datasets['dataset'].unique()}")
        print(f"   Sample cell IDs: {study_datasets['cellID.uniq'].head(5).tolist()}")
    
    # Search for partial matches (e.g., "Zhang" from "QimingZhang2019")
    if len(filename_study_name) > 4:
        partial_name = filename_study_name[:6] if len(filename_study_name) > 6 else filename_study_name
        partial_datasets = cancer_meta[cancer_meta['dataset'].str.contains(partial_name, na=False, case=False)]
        print(f"   Rows with '{partial_name}' in dataset: {len(partial_datasets)}")
        if len(partial_datasets) > 0:
            print(f"   Sample dataset values: {partial_datasets['dataset'].unique()}")
    
    # Analyze dataset cell ID patterns
    print(f"\n3. Analyzing cell ID patterns...")
    print(f"   Dataset cell IDs sample: {dataset_cell_ids[:10]}")
    
    # Extract common patterns from dataset cell IDs
    dataset_patterns = set()
    for cell_id in dataset_cell_ids[:100]:  # Sample first 100
        # Look for common separators and patterns
        if '-' in cell_id:
            parts = cell_id.split('-')
            if len(parts) >= 2:
                dataset_patterns.add(parts[0])  # First part before dash
        if '_' in cell_id:
            parts = cell_id.split('_')
            if len(parts) >= 2:
                dataset_patterns.add(parts[0])  # First part before underscore
    
    print(f"   Common patterns in dataset cell IDs: {sorted(list(dataset_patterns)[:10])}")
    
    # Search for these patterns in metadata cell IDs
    print(f"\n4. Searching for cell ID pattern matches...")
    for pattern in list(dataset_patterns)[:5]:  # Check first 5 patterns
        if len(pattern) > 2:  # Only check meaningful patterns
            pattern_meta = cancer_meta[cancer_meta['cellID.uniq'].str.contains(pattern, na=False)]
            print(f"   Rows with '{pattern}' in cellID.uniq: {len(pattern_meta)}")
            if len(pattern_meta) > 0:
                print(f"     Sample cell IDs: {pattern_meta['cellID.uniq'].head(3).tolist()}")
                print(f"     Associated datasets: {pattern_meta['dataset'].unique()}")
    
    # Check all unique study prefixes in metadata
    print(f"\n5. Analyzing all {cancer_type} study prefixes...")
    prefixes = set()
    for cell_id in cancer_meta['cellID.uniq'].head(1000):  # Sample first 1000
        if '.' in cell_id:
            parts = cell_id.split('.')
            if len(parts) >= 2:
                prefix = f"{parts[0]}.{parts[1]}"
                prefixes.add(prefix)
    
    print(f"   Unique study prefixes found: {sorted(list(prefixes))}")
    
    # Check technology types
    print(f"\n6. Analyzing technology types...")
    print(f"   Unique tech values: {sorted(cancer_meta['tech'].unique())}")
    print(f"   Unique tech.cate values: {sorted(cancer_meta['tech.cate'].unique())}")
    
    # Check publication info
    print(f"\n7. Analyzing publication info...")
    print(f"   Unique pub values: {sorted(cancer_meta['pub'].unique())}")
    
    # Look for year patterns in publications
    if 'Zhang2019' in filename_study_name or '2019' in filename_study_name:
        pub_2019 = cancer_meta[cancer_meta['pub'].str.contains('2019', na=False)]
        print(f"   Rows with '2019' in pub: {len(pub_2019)}")
        if len(pub_2019) > 0:
            print(f"   Sample pub values: {pub_2019['pub'].unique()}")
            print(f"   Associated datasets: {pub_2019['dataset'].unique()}")
    
    # Check dataSource
    print(f"\n8. Analyzing data sources...")
    print(f"   Unique dataSource values: {sorted(cancer_meta['dataSource'].unique())}")
    
    print(f"\n=== MISMATCH SUMMARY ===")
    print(f"Dataset file: {rds_file.name}")
    print(f"Contains {len(dataset_cell_ids)} cells with patterns like: {dataset_cell_ids[0] if dataset_cell_ids else 'N/A'}")
    print(f"{cancer_type} metadata contains {len(cancer_meta)} rows")
    print(f"No matching cell IDs found between dataset and metadata")
    print(f"This suggests the dataset may not have corresponding metadata entries")
    print(f"or there may be a naming/format mismatch between filename and metadata.")

def process_dataset_file(rds_file, cell_type, metadata_df, output_dir, hugo_db, file_index=None, total_files=None):
    """Process a single dataset file"""
    header = f"PROCESSING: {rds_file.name}"
    if file_index is not None and total_files is not None:
        header += f" ({file_index}/{total_files})"
    
    print(f"\n{'='*60}")
    print(header)
    print(f"{'='*60}")
    
    # Load the RDS file
    df, r_data = load_rds_file(rds_file)
    
    if r_data is None:
        print(f"  Failed to load file")
        return None
    
    # Get cell IDs from the SCE object
    dataset_cell_ids = get_cell_ids_from_sce(r_data)
    
    if dataset_cell_ids is None:
        print(f"  Could not extract cell IDs")
        return None
    
    print(f"  Found {len(dataset_cell_ids)} cells in dataset")
    
    # Extract cancer type from filename
    cancer_type = extract_cancer_type_from_filename(rds_file.name)
    print(f"  Cancer type: {cancer_type}")
    
    # Filter metadata for this cancer type and cell type
    cancer_meta = metadata_df[
        (metadata_df['cancerType.old'] == cancer_type) & 
        (metadata_df['stype'] == cell_type)
    ].copy()
    
    print(f"  Metadata rows for {cancer_type} {cell_type}: {len(cancer_meta)}")
    
    if len(cancer_meta) == 0:
        print(f"  ERROR: No metadata found for {cancer_type} {cell_type}")
        print(f"  This indicates a cancer type mismatch in filename vs metadata")
        print(f"  Available cancer types in metadata: {sorted(metadata_df['cancerType.old'].unique())}")
        traceback.print_exc()
        sys.exit(1)
    
    # Debug: Show sample cell IDs from both sources
    print(f"  Sample dataset cell IDs: {dataset_cell_ids[:3]}")
    print(f"  Sample metadata cell IDs: {cancer_meta['cellID.uniq'].head(3).tolist()}")
    
    # Find matching cell IDs by checking if metadata cell IDs end with dataset cell IDs
    print(f"  Matching cell IDs with metadata...")
    
    # Create a set of dataset cell IDs for faster lookup
    dataset_id_set = set(dataset_cell_ids)
    
    # Extract study name from filename to remove from metadata IDs
    # Filename format: CANCER.StudyName.sce.rds
    filename_parts = rds_file.name.replace('.sce.rds', '').split('.')
    if len(filename_parts) >= 2:
        filename_study_name = filename_parts[1]
    else:
        filename_study_name = "unknown"
    
    print(f"  Study name from filename: {filename_study_name}")
    
    # Handle special cases where filename study name doesn't match metadata
    if filename_study_name in ['thisStudy', 'LeiZhang2018']:
        # Both thisStudy and LeiZhang2018 map to zhangLabSS2 for most cancer types
        # Exception: thisStudy maps to zhangLab5P for BC, BCL, ESCA, FTC, MM, OV, PACA, RC, THCA, and UCEC
        if filename_study_name == 'thisStudy' and cancer_type in ['BC', 'BCL', 'ESCA', 'FTC', 'MM', 'OV', 'PACA', 'RC', 'THCA', 'UCEC']:
            actual_study_name = 'zhangLab5P'
        else:
            actual_study_name = 'zhangLabSS2'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'ElhamAzizi2018_10X':
        # Special case for Elham's 10X study
        actual_study_name = 'Elham2018.10X'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'ElhamAzizi2018_Indrop':
        # Special case for Elham's Indrop study
        actual_study_name = 'Elham2018.Indrop'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'PeterSavas2018':
        # Special case for Peter Savas study
        actual_study_name = 'Peter2018'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'LeiZhang2020_10X':
        # Special case for Lei Zhang 2020 10X study
        actual_study_name = 'ZiyiLi10X'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'ChunhongZheng2017':
        # Special case for Chunhong Zheng study
        actual_study_name = 'zhangLabSS2'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'QimingZhang2019_10X':
        # Special case for Qiming Zhang 10X study
        actual_study_name = 'YaoHe10X'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'QimingZhang2019_SS2':
        # Special case for Qiming Zhang SS2 study
        actual_study_name = 'YaoHeSS2'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'DietherLambrechts2018':
        # Special case for Diether Lambrechts study
        actual_study_name = 'Diether2018'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'XinyiGuo2018':
        # Special case for Xinyi Guo study
        actual_study_name = 'zhangLabSS2'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'HanjieLi2019':
        # Special case for Hanjie Li study - metadata uses 2018 instead of 2019
        actual_study_name = 'HanjieLi2018'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    elif filename_study_name == 'YangLiu2021':
        # Special case for Yang Liu study - metadata uses XiliangWang2019
        actual_study_name = 'XiliangWang2019'
        print(f"  Mapped study name: {filename_study_name} -> {actual_study_name}")
    else:
        actual_study_name = filename_study_name
    
    # Remove study prefix from metadata cell IDs to get actual cell IDs
    # Special handling for LIHC.LichunMa2019 - use original filename cancer type for prefix
    if rds_file.name.startswith('LIHC.LichunMa2019'):
        prefix_cancer_type = 'LIHC'  # Use original from filename
    else:
        prefix_cancer_type = cancer_type  # Use mapped cancer type
    
    study_prefix = f"{prefix_cancer_type}.{actual_study_name}."
    extracted_cell_ids = cancer_meta['cellID.uniq'].str.replace(study_prefix, "", regex=False)
    
    # Special handling for XinyiGuo2018 which has dataset cells already prefixed with LUNG.
    # The metadata format is LUNG.zhangLabSS2.LUNG.NTH-X-XXXX but dataset format is LUNG.NTH-X-XXXX
    if filename_study_name == 'XinyiGuo2018':
        # For this case, we need to match the extracted cell IDs directly with dataset cell IDs
        # since both already have the LUNG. prefix
        pass  # extracted_cell_ids should now be like "LUNG.NTH-123-0617"
    
    print(f"  Using study prefix: {study_prefix}")
    print(f"  Sample extracted cell IDs: {extracted_cell_ids.head(3).tolist()}")
    
    # Create set of dataset cell IDs for matching
    dataset_id_set = set(dataset_cell_ids)
    
    # Find matches
    match_mask = extracted_cell_ids.isin(dataset_id_set)
    
    # Add the extracted cell IDs to the metadata for later use
    cancer_meta['cell_suffix'] = extracted_cell_ids
    matching_meta_df = cancer_meta[match_mask]
    
    print(f"  Used study prefix removal strategy")
    print(f"  Sample metadata cell IDs: {cancer_meta['cellID.uniq'].head(3).tolist()}")
    
    if len(matching_meta_df) == 0:
        print(f"  ERROR: No matching cell IDs found in metadata!")
        print(f"  This means we're losing {len(dataset_cell_ids)} cells from {rds_file.name}")
        print(f"  Expected study prefix: {study_prefix}")
        print(f"  Sample dataset IDs: {dataset_cell_ids[:5]}")
        print(f"  Sample metadata IDs: {cancer_meta['cellID.uniq'].head(5).tolist()}")
        
        # Try to find any metadata entries that contain parts of our dataset cell IDs
        print(f"  Searching for partial matches...")
        partial_matches = []
        for dataset_id in dataset_cell_ids[:10]:  # Check first 10
            for meta_id in cancer_meta['cellID.uniq'].head(100):  # Check first 100 metadata
                if any(part in meta_id for part in dataset_id.split('_') if len(part) > 3):
                    partial_matches.append((dataset_id, meta_id))
        
        if partial_matches:
            print(f"  Found {len(partial_matches)} partial matches:")
            for dm, mm in partial_matches[:5]:
                print(f"    {dm} <-> {mm}")
        else:
            print(f"  No partial matches found - this dataset may not have metadata entries")
        
        # Run detailed exploration before exiting
        explore_dataset_metadata_mismatch(rds_file, cell_type, metadata_df, dataset_cell_ids, cancer_type)
        
        traceback.print_exc()
        sys.exit(1)
    
    print(f"  Found {len(matching_meta_df)} matching cells in metadata")
    cells_lost = len(dataset_cell_ids) - len(matching_meta_df)
    if cells_lost > 0:
        print(f"  WARNING: Lost {cells_lost} cells during matching!")
        print(f"  Expected study prefix: {study_prefix}")
        # Find which dataset IDs are not in the extracted metadata IDs
        unmatched_dataset_ids = [id for id in dataset_cell_ids if id not in extracted_cell_ids.values]
        print(f"  Sample unmatched dataset IDs: {unmatched_dataset_ids[:10]}")
        print(f"  Sample extracted metadata IDs: {extracted_cell_ids.head(10).tolist()}")
        print(f"  Continuing with {len(matching_meta_df)} matched cells...")
    
    # Create AnnData object from full SCE once (outside the location loop)
    full_h5ad_path = output_dir / f"{rds_file.stem}_{cell_type}_full.h5ad"
    adata = create_anndata_from_sce(r_data, dataset_cell_ids, full_h5ad_path, hugo_db)
    
    if adata is None:
        print(f"    Failed to create AnnData object")
        traceback.print_exc()
        sys.exit(1)
    
    # Group by location to create separate data objects
    location_groups = matching_meta_df.groupby('loc')
    
    data_objects = []
    
    for loc_code, group in location_groups:
        print(f"    Processing location: {loc_code} ({len(group)} cells)")
        
        # Map location code to full location
        location = map_location_code_to_location(loc_code, cancer_type)
        
        # Create h5ad file for this group
        h5ad_filename = f"{rds_file.stem}_{cell_type}_{loc_code}.h5ad"
        h5ad_path = output_dir / h5ad_filename
        
        # Get cell IDs for this group using the suffix matching
        group_dataset_ids = list(group['cell_suffix'])
        
        # Subset to this location group
        cell_mask = [cell_id in group_dataset_ids for cell_id in adata.obs.index]
        adata_subset = adata[cell_mask, :].copy()
        
        # Save subset
        adata_subset.write_h5ad(h5ad_path)
        
        # Get additional info from metadata
        sample_row = group.iloc[0]  # Take first row as representative
        
        # Determine donor type based on location
        if loc_code == 'N':
            donor_type = 'healthy'
        else:
            donor_type = 'cancer'
        
        # Create data object
        data_object = {
            "perturbation_type": "control",  # These are observational datasets
            "perturbation_extra_info": {},
            "t_cell_subtype": cell_type,
            "t_cell_subtype_extra_info": {},
            "donor_type": donor_type,
            "donor_extra_info": {
                "cancer_type": cancer_type if donor_type == 'cancer' else None
            },
            "time_point": "unknown",
            "location": location,
            "cell_count": len(group),
            "extra_info": {
                "dataset": sample_row['dataset'],
                "tech": sample_row['tech'],
                "tech_cate": sample_row['tech.cate'],
                "dataSource": sample_row['dataSource'],
                "pub": sample_row['pub']
            },
            "anndata_object": {
                "h5ad_path": f"data/{h5ad_filename}",
                "var_columns": list(adata_subset.var.columns),
                "obs_columns": list(adata_subset.obs.columns),
                "n_obs": adata_subset.n_obs,
                "n_vars": adata_subset.n_vars
            }
        }
        
        data_objects.append(data_object)
    
    # Clean up full h5ad file after processing all location groups
    if full_h5ad_path.exists():
        full_h5ad_path.unlink()
    
    return data_objects

def main():
    try:
        # Continue from file index (set to 9 to continue from where we left off)
        last = -1
        
        # Load HUGO gene database first
        print("Loading HUGO gene database...")
        hugo_db = load_hugo_genes()
        
        # Define paths
        base_dir = Path("data") / "zenodo" / "5461803" / "data"
        meta_file_path = base_dir / "data.metaInfo" / "data" / "metaInfo" / "panC.freq.all.meta.tb.rds"
        cd4_dir = base_dir / "data.expression" / "data" / "expression" / "CD4" / "byDataset"
        cd8_dir = base_dir / "data.expression" / "data" / "expression" / "CD8" / "byDataset"
        
        # Create output directory
        output_dir = Path("h5ads")
        output_dir.mkdir(exist_ok=True)
        
        print("Loading grand metadata file...")
        
        # Load the grand metadata file
        meta_df, meta_r_data = load_rds_file(meta_file_path)
        if meta_df is None:
            print("Failed to load grand metadata file")
            sys.exit(1)
        
        print(f"Loaded metadata with {len(meta_df)} rows")
        
        # Debug metadata columns and values
        print(f"Metadata columns: {list(meta_df.columns)}")
        print(f"Unique cancer types: {sorted(meta_df['cancerType.old'].unique())}")
        print(f"Unique cell types: {sorted(meta_df['stype'].unique())}")
        
        # Track total cells processed
        total_dataset_cells = 0
        total_matched_cells = 0
        
        # Initialize the datasets structure
        datasets = [{
            "id_on_repo": "5461803",
            "repo_name": "zenodo",
            "record_name": "Pan-cancer single-cell T-cell atlas",
            "url": "https://zenodo.org/record/5461803",
            "description": "Pan-cancer single-cell RNA-seq atlas of CD4+ and CD8+ T cells across multiple cancer types and locations. This is primarily an observational dataset with control perturbation_type, containing T cells from tumor, normal, blood, and lymph node samples.",
            "data_objects": []
        }]
        
        all_data_objects = []
        
        def process_cell_type_files(cell_type, files_dir, last_index=-1):
            """Process all files for a given cell type"""
            nonlocal total_dataset_cells, total_matched_cells, all_data_objects
            
            print(f"\n=== Processing {cell_type} datasets ===")
            files = list(files_dir.glob("*.sce.rds"))
            print(f"Found {len(files)} {cell_type} files")
                    
            for i, rds_file in enumerate(sorted(files), 1):
                # Skip files before the 'last' index (only for CD4)
                if cell_type == "CD4" and i <= last_index:
                    print(f"Skipping {rds_file.name} (file {i}/{len(files)})")
                    continue
                    
                try:
                    # Count cells in this file first
                    df, r_data = load_rds_file(rds_file)
                    if r_data:
                        dataset_cell_ids = get_cell_ids_from_sce(r_data)
                        if dataset_cell_ids:
                            total_dataset_cells += len(dataset_cell_ids)
                    
                    data_objects = process_dataset_file(rds_file, cell_type, meta_df, output_dir, hugo_db, i, len(files))
                    if data_objects:
                        all_data_objects.extend(data_objects)
                        # Count matched cells
                        for obj in data_objects:
                            total_matched_cells += obj["cell_count"]
                except Exception as e:
                    print(f"Error processing {rds_file.name}: {e}")
                    traceback.print_exc()
                    sys.exit(1)
        
        # Process both cell types
        process_cell_type_files("CD4", cd4_dir, last)
        process_cell_type_files("CD8", cd8_dir)
        
        # Add all data objects to the dataset
        datasets[0]["data_objects"] = all_data_objects
        
        # Save datasets.json
        datasets_path = Path("datasets.json")
        with open(datasets_path, 'w') as f:
            json.dump(datasets, f, indent=2)
        
        print(f"\n=== Conversion Summary ===")
        print(f"Total cells in dataset files: {total_dataset_cells}")
        print(f"Total cells matched with metadata: {total_matched_cells}")
        print(f"Cells lost: {total_dataset_cells - total_matched_cells}")
        print(f"Total data objects created: {len(all_data_objects)}")
        print(f"Datasets JSON saved to: {datasets_path}")
        print(f"H5AD files saved to: {output_dir}")
        
        # Summary by location
        location_counts = {}
        cell_counts = {}
        for obj in all_data_objects:
            loc = obj["location"]
            location_counts[loc] = location_counts.get(loc, 0) + 1
            cell_counts[loc] = cell_counts.get(loc, 0) + obj["cell_count"]
        
        print(f"\nBreakdown by location:")
        for loc, count in location_counts.items():
            print(f"  {loc}: {count} data objects, {cell_counts[loc]} cells")
            
    except Exception as e:
        print(f"Fatal error in main: {e}")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
