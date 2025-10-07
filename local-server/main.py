#!/usr/bin/env python3
"""
Local development server for INSITE website with dynamic UMAP generation.
"""

import http.server
import socket
import socketserver
import os
import sys
import time
import urllib.parse
import json
import hashlib
import argparse
from pathlib import Path
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import numpy as np
import io

class InsiteHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP request handler for INSITE website."""
    
    def __init__(self, *args, data_root=None, **kwargs):
        # Store data root path
        self.data_root = Path(data_root) if data_root else Path(__file__).parent.parent / "website" / "data"
        
        # Set the directory to serve files from (website folder)
        super().__init__(*args, directory=str(Path(__file__).parent.parent / "website"), **kwargs)
        
        # Load datasets for generating realistic labels after data_root is set
        self.datasets = self._load_datasets()
    
    def _load_datasets(self):
        """Load datasets from JSON file."""
        try:
            datasets_path = self.data_root / "datasets.json"
            with open(datasets_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Warning: Could not load datasets.json from {datasets_path}: {e}")
            return []
    
    def do_GET(self):
        """Handle GET requests, including dynamic image generation."""
        parsed_path = urllib.parse.urlparse(self.path)
        
        # Check if this is a request for datasets.json from data folder
        if parsed_path.path == '/data/datasets.json':
            self.serve_datasets_json()
        # Check if this is a request for genes.json from data folder
        elif parsed_path.path == '/data/genes.json':
            self.serve_genes_json()
        # Check if this is a request for a UMAP image
        elif parsed_path.path.startswith('/images/explore/umaps/'):
            self.serve_explore_umap_image(parsed_path.path, parsed_path.query)
        # Check if this is a request for a volcano plot
        elif parsed_path.path.startswith('/images/explore/volcanos/'):
            self.serve_explore_volcano_image(parsed_path.path, parsed_path.query)
        # Check if this is a request for a predict UMAP image
        elif parsed_path.path.startswith('/images/predict/umaps/'):
            self.serve_predict_umap_image(parsed_path.path, parsed_path.query)
        # Check if this is a request for an optimize UMAP image
        elif parsed_path.path.startswith('/images/optimize/umaps/'):
            self.serve_optimize_umap_image(parsed_path.path, parsed_path.query)
        # Check if this is a request for a model/environment histogram
        elif parsed_path.path.startswith('/images/predict/histograms/'):
            self.serve_model_environment_histogram(parsed_path.path, parsed_path.query)
        else:
            # Serve static files normally
            super().do_GET()
    
    def get_labels_for_color_by(self, color_by):
        """Get appropriate labels based on the color_by parameter."""
        # Flatten data objects from all repositories
        all_data_objects = []
        for repo in self.datasets:
            all_data_objects.extend(repo.get('data_objects', []))
        
        if color_by == 'tcell_subtype':
            return list(set(d['t_cell_subtype'] for d in all_data_objects))
        elif color_by == 'control_vs_treated':
            return ['Control', 'Treated']
        elif color_by == 'time_point':
            return list(set(d['time_point'] for d in all_data_objects))
        elif color_by == 'donor_type':
            return list(set(d['donor_type'] for d in all_data_objects))
        elif color_by == 'tissue_organ':
            return list(set(d['location'] for d in all_data_objects))
        else:
            # Default fallback
            return ['CD4+ T', 'CD8+ T', 'Treg', 'Th1', 'Th2', 'Th17', 'Tfh']
    
    def sort_dict(self, d):
        """Recursively sort dictionary by keys."""
        if isinstance(d, dict):
            return {k: self.sort_dict(v) for k, v in sorted(d.items())}
        return d
    
    def generate_sha256_hash(self, params):
        """Generate SHA256 hash from parameters with sorted keys."""
        sorted_params = self.sort_dict(params)
        json_string = json.dumps(sorted_params, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(json_string.encode()).hexdigest()
    
    def serve_datasets_json(self):
        """Serve datasets.json from the data root folder."""
        #time.sleep(20)
        try:
            datasets_path = self.data_root / "datasets.json"
            with open(datasets_path, 'r') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(content.encode())))
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            
            self.wfile.write(content.encode())
            
        except Exception as e:
            print(f"[ERROR] Error serving datasets.json: {e}")
            self.send_error(404, f"datasets.json not found: {str(e)}")
    
    def serve_genes_json(self):
        """Serve genes.json from the data root folder."""
        try:
            genes_path = self.data_root / "genes.json"
            with open(genes_path, 'r') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(content.encode())))
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            
            self.wfile.write(content.encode())
            
        except Exception as e:
            print(f"[ERROR] Error serving genes.json: {e}")
            self.send_error(404, f"genes.json not found: {str(e)}")

    def verify_filename_hash(self, filename, query_params):
        """Verify that the filename matches the SHA256 hash of query parameters."""
        try:
            # Extract hash from filename (remove .png extension)
            expected_hash = Path(filename).stem
            
            # Reconstruct parameters from query string
            params = {}
            for key, values in query_params.items():
                if key == 'filters':
                    # Parse JSON string back to object
                    try:
                        params[key] = json.loads(values[0])
                    except:
                        params[key] = values[0]
                elif len(values) == 1:
                    params[key] = values[0]
                else:
                    params[key] = values
            
            # Generate hash from parameters
            actual_hash = self.generate_sha256_hash(params)
            
            return expected_hash == actual_hash, actual_hash
        except Exception as e:
            print(f"Error verifying filename hash: {e}")
            return False, None
    
    
    def serve_explore_umap_image(self, path, query_string):
        """Generate and serve a UMAP plot with realistic labels."""
        try:
            # Parse query parameters
            query_params = urllib.parse.parse_qs(query_string)
            filename = Path(path).name
            
            # Verify filename hash
            is_valid, actual_hash = self.verify_filename_hash(filename, query_params)
            if not is_valid:
                print(f"[ERROR] Invalid filename hash for UMAP image: {filename}")
                print(f"[ERROR] Expected hash: {Path(filename).stem}")
                print(f"[ERROR] Actual hash: {actual_hash}")
                self.send_error(400, "Invalid filename hash")
                return
            
            print(f"[INFO] Valid UMAP image request: {filename}")
            
            # Extract parameters from query string
            color_by = query_params.get('colorBy', ['tcell_subtype'])[0]
            subplot_by = query_params.get('subplotBy', ['none'])[0]
            filters = {}
            if 'filters' in query_params:
                try:
                    filters = json.loads(query_params['filters'][0])
                except:
                    filters = {}
            
            # Get appropriate labels for this visualization
            color_labels = self.get_labels_for_color_by(color_by)
            
            # Generate random UMAP-like data
            n_points = np.random.randint(1000, 5000)
            n_clusters = len(color_labels)
            
            # Use a color palette appropriate for the data type
            if color_by == 'control_vs_treated':
                colors = ['#1f77b4', '#ff7f0e']  # Blue for control, orange for treated
            elif color_by == 'tcell_subtype':
                colors = plt.cm.Set1(np.linspace(0, 1, n_clusters))
            else:
                colors = plt.cm.tab10(np.linspace(0, 1, n_clusters))
            
            # Handle subplots
            if subplot_by != 'none':
                subplot_labels = self.get_labels_for_color_by(subplot_by)
                n_subplots = len(subplot_labels)
                
                # Create subplot grid
                ncols = min(3, n_subplots)
                nrows = (n_subplots + ncols - 1) // ncols
                fig, axes = plt.subplots(nrows, ncols, figsize=(5*ncols, 4*nrows))
                
                # Handle single subplot case
                if n_subplots == 1:
                    axes = [axes]
                elif nrows == 1:
                    axes = axes if hasattr(axes, '__len__') else [axes]
                else:
                    axes = axes.flatten()
                
                for subplot_idx, subplot_label in enumerate(subplot_labels):
                    ax = axes[subplot_idx]
                    
                    for i, color_label in enumerate(color_labels):
                        # Generate cluster center
                        center_x = np.random.uniform(-10, 10)
                        center_y = np.random.uniform(-10, 10)
                        
                        # Generate points around center (fewer points per subplot)
                        cluster_size = (n_points // n_clusters // n_subplots) + np.random.randint(-20, 20)
                        x = np.random.normal(center_x, np.random.uniform(1, 3), cluster_size)
                        y = np.random.normal(center_y, np.random.uniform(1, 3), cluster_size)
                        
                        ax.scatter(x, y, c=[colors[i]], alpha=0.6, s=1, label=color_label)
                    
                    ax.set_title(f'{subplot_label}', fontsize=12, fontweight='bold')
                    ax.set_xticks([])
                    ax.set_yticks([])
                    ax.grid(True, alpha=0.3)
                    
                
                # Hide unused subplots
                for i in range(n_subplots, len(axes)):
                    axes[i].set_visible(False)
                
                # Set overall title
                title_map = {
                    'tcell_subtype': 'T-cell Subtypes',
                    'control_vs_treated': 'Control vs Treated',
                    'time_point': 'Time Points',
                    'donor_type': 'Donor Types',
                    'tissue_organ': 'Tissue/Organ'
                }
                subplot_title_map = title_map.copy()
                
                # fig.suptitle(f'scRNA-seq UMAP of T-cells', 
                #           fontsize=16, fontweight='bold')
                
                # Add legend outside the plot area with rectangular patches
                from matplotlib.patches import Patch
                legend_elements = [Patch(facecolor=colors[i], label=color_labels[i]) for i in range(len(color_labels))]
                #fig.legend(handles=legend_elements, bbox_to_anchor=(1.02, 0.5), loc='center left', fontsize=10)
                fig.legend(handles=legend_elements, loc='lower right', fontsize=10)
                
            else:
                # Single plot (no subplots)
                fig, ax = plt.subplots(figsize=(10, 8))
                
                for i, label in enumerate(color_labels):
                    # Generate cluster center
                    center_x = np.random.uniform(-10, 10)
                    center_y = np.random.uniform(-10, 10)
                    
                    # Generate points around center
                    cluster_size = n_points // n_clusters + np.random.randint(-50, 50)
                    x = np.random.normal(center_x, np.random.uniform(1, 3), cluster_size)
                    y = np.random.normal(center_y, np.random.uniform(1, 3), cluster_size)
                    
                    ax.scatter(x, y, c=[colors[i]], alpha=0.6, s=1, label=label)
                
                ax.set_xlabel('UMAP 1', fontsize=12)
                ax.set_ylabel('UMAP 2', fontsize=12)
                
                # Set title based on color_by
                title_map = {
                    'tcell_subtype': 'T-cell Subtypes',
                    'control_vs_treated': 'Control vs Treated',
                    'time_point': 'Time Points',
                    'donor_type': 'Donor Types',
                    'tissue_organ': 'Tissue/Organ'
                }
                ax.set_title(f'UMAP colored by {title_map.get(color_by, "T-cell Subtypes")}', 
                            fontsize=14, fontweight='bold')
                
                ax.grid(True, alpha=0.3)
                
                # Remove axes ticks for cleaner look
                ax.set_xticks([])
                ax.set_yticks([])
                
                # Add legend outside the plot area with rectangular patches
                from matplotlib.patches import Patch
                legend_elements = [Patch(facecolor=colors[i], label=color_labels[i]) for i in range(len(color_labels))]
                # ax.legend(handles=legend_elements, bbox_to_anchor=(1.05, 0.5), loc='center left')
                ax.legend(handles=legend_elements, loc='lower right')
            
            plt.tight_layout()
            
            # Save to bytes buffer
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
            img_buffer.seek(0)
            plt.close()
            
            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'image/png')
            self.send_header('Content-Length', str(len(img_buffer.getvalue())))
            self.send_header('Cache-Control', 'no-cache')  # Don't cache for dynamic content
            self.end_headers()
            
            self.wfile.write(img_buffer.getvalue())
            
        except Exception as e:
            print(f"[ERROR] Error generating UMAP image: {e}")
            self.send_error(500, f"Error generating image: {str(e)}")
    
    def serve_explore_volcano_image(self, path, query_string):
        """Generate and serve a volcano plot with realistic data."""
        try:
            # Parse query parameters
            query_params = urllib.parse.parse_qs(query_string)
            filename = Path(path).name
            
            # Verify filename hash
            is_valid, actual_hash = self.verify_filename_hash(filename, query_params)
            if not is_valid:
                print(f"[ERROR] Invalid filename hash for volcano image: {filename}")
                print(f"[ERROR] Expected hash: {Path(filename).stem}")
                print(f"[ERROR] Actual hash: {actual_hash}")
                self.send_error(400, "Invalid filename hash")
                return
            
            print(f"[INFO] Valid volcano image request: {filename}")
            
            # Extract parameters from query string
            variable = query_params.get('variable', ['control_vs_treated'])[0]
            baseline = query_params.get('baseline', ['control'])[0]
            target = query_params.get('target', ['treated'])[0]
            filters = {}
            if 'filters' in query_params:
                try:
                    filters = json.loads(query_params['filters'][0])
                except:
                    filters = {}
            
            # Generate random volcano plot data
            n_genes = np.random.randint(5000, 15000)
            
            # Generate log fold changes (mostly around 0, some extreme values)
            log_fc = np.random.normal(0, 1, n_genes)
            # Add some genes with significant changes
            n_significant = int(n_genes * 0.1)  # 10% significant
            significant_indices = np.random.choice(n_genes, n_significant, replace=False)
            log_fc[significant_indices] = np.random.normal(0, 2.5, n_significant)
            
            # Generate p-values (most non-significant, some significant)
            p_values = np.random.beta(0.5, 2, n_genes)  # Skewed towards higher p-values
            p_values[significant_indices] = np.random.beta(2, 10, n_significant)  # Lower p-values for significant genes
            
            # Convert to -log10(p-value)
            neg_log_p = -np.log10(np.maximum(p_values, 1e-300))  # Avoid log(0)
            
            # Create the plot
            fig, ax = plt.subplots(figsize=(8, 6))
            
            # Define significance thresholds
            fc_threshold = 1.0  # log2 fold change threshold
            p_threshold = 0.05  # p-value threshold
            neg_log_p_threshold = -np.log10(p_threshold)
            
            # Color points based on significance
            colors = []
            for i in range(n_genes):
                if abs(log_fc[i]) > fc_threshold and neg_log_p[i] > neg_log_p_threshold:
                    if log_fc[i] > 0:
                        colors.append('#d62728')  # Red for upregulated
                    else:
                        colors.append('#1f77b4')  # Blue for downregulated
                else:
                    colors.append('#808080')  # Gray for non-significant
            
            # Create scatter plot
            ax.scatter(log_fc, neg_log_p, c=colors, alpha=0.6, s=1)
            
            # Add threshold lines
            ax.axhline(y=neg_log_p_threshold, color='black', linestyle='--', alpha=0.5, linewidth=1)
            ax.axvline(x=fc_threshold, color='black', linestyle='--', alpha=0.5, linewidth=1)
            ax.axvline(x=-fc_threshold, color='black', linestyle='--', alpha=0.5, linewidth=1)
            
            # Labels and title
            ax.set_xlabel('Log₂ Fold Change', fontsize=12)
            ax.set_ylabel('-Log₁₀ P-value', fontsize=12)
            
            # Create readable labels for baseline and target
            label_map = {
                'control': 'Control',
                'treated': 'Treated',
                'cd4_t': 'CD4+ T',
                'cd8_t': 'CD8+ T',
                'treg': 'Treg',
                'memory_t': 'Memory T',
                'naive_t': 'Naive T',
                'healthy': 'Healthy',
                'diseased': 'Diseased',
                'young': 'Young',
                'old': 'Old',
                'pbmc': 'PBMC',
                'lymph_node': 'Lymph Node',
                'spleen': 'Spleen',
                'blood': 'Blood'
            }
            
            baseline_label = label_map.get(baseline, baseline.replace('_', ' ').title())
            target_label = label_map.get(target, target.replace('_', ' ').title())
            
            # Create variable label
            variable_map = {
                'control_vs_treated': 'Treatment',
                'tcell_subtype': 'T-cell Subtype',
                'time_point': 'Time Point',
                'donor_type': 'Donor Type',
                'tissue_organ': 'Tissue/Organ'
            }
            variable_label = variable_map.get(variable, variable.replace('_', ' ').title())
            
            # ax.set_title(f'Differential Expression ({variable_label}): {target_label} vs {baseline_label}', 
            #            fontsize=14, fontweight='bold')
            
            # Add legend outside the plot area
            from matplotlib.patches import Patch
            legend_elements = [
                Patch(facecolor='#d62728', label='Upregulated'),
                Patch(facecolor='#1f77b4', label='Downregulated'),
                Patch(facecolor='#808080', label='Not significant')
            ]
            # ax.legend(handles=legend_elements, bbox_to_anchor=(1.05, 0.5), loc='center left')
            ax.legend(handles=legend_elements, loc='lower right')
            
            # Grid
            ax.grid(True, alpha=0.3)
            
            # Set reasonable axis limits
            ax.set_xlim(-6, 6)
            ax.set_ylim(0, max(neg_log_p) * 1.1)
            
            plt.tight_layout()
            
            # Save to bytes buffer
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
            img_buffer.seek(0)
            plt.close()
            
            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'image/png')
            self.send_header('Content-Length', str(len(img_buffer.getvalue())))
            self.send_header('Cache-Control', 'no-cache')  # Don't cache for dynamic content
            self.end_headers()
            
            self.wfile.write(img_buffer.getvalue())
            
        except Exception as e:
            print(f"[ERROR] Error generating volcano plot: {e}")
            self.send_error(500, f"Error generating volcano plot: {str(e)}")
    
    def serve_predict_umap_image(self, path, query_string):
        """Generate and serve a UMAP plot with prediction overlay for knockout prediction."""
        try:
            # Parse parameters from the request
            filename = Path(path).stem
            
            # Extract filters from filename
            filters = {
                'tcell_subtype': 'all',
                'donor_type': 'all', 
                'time_point': 'all',
                'tissue_organ': 'all'
            }
            
            genes_count = 0
            color_by = 'tcell_subtype'  # default
            
            # Parse filename parts
            if 'tcell-' in filename:
                import re
                match = re.search(r'tcell-([^_]+)', filename)
                if match:
                    filters['tcell_subtype'] = match.group(1).replace('-', ' ').title()
            
            if 'donor-' in filename:
                import re
                match = re.search(r'donor-([^_]+)', filename)
                if match:
                    filters['donor_type'] = match.group(1).replace('-', ' ').title()
            
            if 'time-' in filename:
                import re
                match = re.search(r'time-([^_]+)', filename)
                if match:
                    filters['time_point'] = match.group(1)
            
            if 'tissue-' in filename:
                import re
                match = re.search(r'tissue-([^_]+)', filename)
                if match:
                    filters['tissue_organ'] = match.group(1).replace('-', ' ').title()
            
            # Parse color by parameter
            if 'color-tcell-subtype' in filename:
                color_by = 'tcell_subtype'
            elif 'color-control-vs-treated' in filename:
                color_by = 'control_vs_treated'
            elif 'color-time-point' in filename:
                color_by = 'time_point'
            elif 'color-donor-type' in filename:
                color_by = 'donor_type'
            elif 'color-tissue-organ' in filename:
                color_by = 'tissue_organ'
            
            if 'genes-' in filename:
                import re
                match = re.search(r'genes-(\d+)', filename)
                if match:
                    genes_count = int(match.group(1))
            
            # Generate random UMAP-like data
            n_points = np.random.randint(1000, 3000)
            
            # Create the plot
            fig, ax = plt.subplots(figsize=(8, 6))
            
            # Get appropriate labels for coloring
            color_labels = self.get_labels_for_color_by(color_by)
            
            # Use a color palette appropriate for the data type
            if color_by == 'control_vs_treated':
                colors = ['#1f77b4', '#ff7f0e']  # Blue for control, orange for treated
            elif color_by == 'tcell_subtype':
                colors = plt.cm.Set1(np.linspace(0, 1, len(color_labels)))
            else:
                colors = plt.cm.tab10(np.linspace(0, 1, len(color_labels)))
            
            # Generate base UMAP data based on color_by parameter
            if filters['tcell_subtype'] != 'all' and color_by == 'tcell_subtype':
                # Generate data focused on the selected cell type
                center_x = np.random.uniform(-5, 5)
                center_y = np.random.uniform(-5, 5)
                x = np.random.normal(center_x, 2, n_points)
                y = np.random.normal(center_y, 2, n_points)
                color = colors[0]  # Use first color for selected population
                label = filters['tcell_subtype']
                ax.scatter(x, y, c=color, alpha=0.6, s=1, label=label)
            else:
                # Generate mixed population data based on color_by
                for i, label in enumerate(color_labels):
                    center_x = np.random.uniform(-8, 8)
                    center_y = np.random.uniform(-8, 8)
                    cluster_size = n_points // len(color_labels)
                    x_cluster = np.random.normal(center_x, 1.5, cluster_size)
                    y_cluster = np.random.normal(center_y, 1.5, cluster_size)
                    ax.scatter(x_cluster, y_cluster, c=colors[i], alpha=0.6, s=1, label=label)
                
                # Set up for prediction overlay
                x = np.concatenate([np.random.normal(np.random.uniform(-8, 8), 1.5, n_points // len(color_labels)) for _ in range(len(color_labels))])
                y = np.concatenate([np.random.normal(np.random.uniform(-8, 8), 1.5, n_points // len(color_labels)) for _ in range(len(color_labels))])
            
            # Add prediction overlay if genes are selected
            if genes_count > 0:
                # Generate prediction area (red circle)
                pred_center_x = np.mean(x) + np.random.uniform(-2, 2)
                pred_center_y = np.mean(y) + np.random.uniform(-2, 2)
                
                # Circle size based on number of genes selected
                circle_radius = 1 + (genes_count / 20)  # Larger circle for more genes
                
                circle = plt.Circle((pred_center_x, pred_center_y), circle_radius, 
                                  color='red', fill=False, linewidth=3, alpha=0.8, 
                                  linestyle='--', label=f'Knockout Prediction ({genes_count} genes)')
                ax.add_patch(circle)
                
                # Add some scattered points in prediction area to show effect
                pred_points = 50
                pred_x = np.random.normal(pred_center_x, circle_radius/2, pred_points)
                pred_y = np.random.normal(pred_center_y, circle_radius/2, pred_points)
                ax.scatter(pred_x, pred_y, c='red', alpha=0.8, s=10, marker='x', label='Predicted cells')
            
            # Styling
            ax.set_xlabel('UMAP 1', fontsize=12)
            ax.set_ylabel('UMAP 2', fontsize=12)
            
            # Create title based on filters
            title_parts = []
            if filters['tcell_subtype'] != 'all':
                title_parts.append(f"T-cell: {filters['tcell_subtype']}")
            if filters['donor_type'] != 'all':
                title_parts.append(f"Donor: {filters['donor_type']}")
            if filters['time_point'] != 'all':
                title_parts.append(f"Time: {filters['time_point']}")
            if filters['tissue_organ'] != 'all':
                title_parts.append(f"Tissue: {filters['tissue_organ']}")
            
            if title_parts:
                title = f"Cell Population: {', '.join(title_parts)}"
            else:
                title = "All Cell Populations"
            
            if genes_count > 0:
                title += f" | Knockout Prediction ({genes_count} genes)"
            
            ax.set_title(title, fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            
            # Remove axes ticks for cleaner look
            ax.set_xticks([])
            ax.set_yticks([])
            
            # Add legend
            # ax.legend(bbox_to_anchor=(1.05, 0.5), loc='center left')
            ax.legend(loc='lower right')
            
            plt.tight_layout()
            
            # Save to bytes buffer
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
            img_buffer.seek(0)
            plt.close()
            
            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'image/png')
            self.send_header('Content-Length', str(len(img_buffer.getvalue())))
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            
            self.wfile.write(img_buffer.getvalue())
            
        except Exception as e:
            print(f"Error generating predict UMAP image: {e}")
            self.send_error(500, f"Error generating predict UMAP image: {str(e)}")
    
    def serve_optimize_umap_image(self, path, query_string):
        """Generate and serve a UMAP plot for optimization target selection."""
        try:
            # Parse parameters from the request
            filename = Path(path).stem
            
            # Extract filters from filename
            filters = {
                'tcell_subtype': 'all',
                'donor_type': 'all', 
                'time_point': 'all',
                'tissue_organ': 'all'
            }
            
            color_by = 'tcell_subtype'  # default
            
            # Parse filename parts
            if 'tcell-' in filename:
                import re
                match = re.search(r'tcell-([^_]+)', filename)
                if match:
                    filters['tcell_subtype'] = match.group(1).replace('-', ' ').title()
            
            if 'donor-' in filename:
                import re
                match = re.search(r'donor-([^_]+)', filename)
                if match:
                    filters['donor_type'] = match.group(1).replace('-', ' ').title()
            
            if 'time-' in filename:
                import re
                match = re.search(r'time-([^_]+)', filename)
                if match:
                    filters['time_point'] = match.group(1)
            
            if 'tissue-' in filename:
                import re
                match = re.search(r'tissue-([^_]+)', filename)
                if match:
                    filters['tissue_organ'] = match.group(1).replace('-', ' ').title()
            
            # Parse color by parameter
            if 'color-tcell-subtype' in filename:
                color_by = 'tcell_subtype'
            elif 'color-control-vs-treated' in filename:
                color_by = 'control_vs_treated'
            elif 'color-time-point' in filename:
                color_by = 'time_point'
            elif 'color-donor-type' in filename:
                color_by = 'donor_type'
            elif 'color-tissue-organ' in filename:
                color_by = 'tissue_organ'
            
            # Generate random UMAP-like data
            n_points = np.random.randint(2000, 4000)
            
            # Create the plot
            fig, ax = plt.subplots(figsize=(10, 8))
            
            # Get appropriate labels for coloring
            color_labels = self.get_labels_for_color_by(color_by)
            
            # Use a color palette appropriate for the data type
            if color_by == 'control_vs_treated':
                colors = ['#1f77b4', '#ff7f0e']  # Blue for control, orange for treated
            elif color_by == 'tcell_subtype':
                colors = plt.cm.Set1(np.linspace(0, 1, len(color_labels)))
            else:
                colors = plt.cm.tab10(np.linspace(0, 1, len(color_labels)))
            
            # Generate base UMAP data based on color_by parameter
            if filters['tcell_subtype'] != 'all' and color_by == 'tcell_subtype':
                # Generate data focused on the selected cell type
                center_x = np.random.uniform(-6, 6)
                center_y = np.random.uniform(-6, 6)
                x = np.random.normal(center_x, 2.5, n_points)
                y = np.random.normal(center_y, 2.5, n_points)
                color = colors[0]  # Use first color for selected population
                label = filters['tcell_subtype']
                ax.scatter(x, y, c=color, alpha=0.6, s=2, label=label)
            else:
                # Generate mixed population data with distinct clusters based on color_by
                for i, label in enumerate(color_labels):
                    center_x = np.random.uniform(-8, 8)
                    center_y = np.random.uniform(-8, 8)
                    cluster_size = n_points // len(color_labels)
                    x_cluster = np.random.normal(center_x, 1.8, cluster_size)
                    y_cluster = np.random.normal(center_y, 1.8, cluster_size)
                    ax.scatter(x_cluster, y_cluster, c=colors[i], alpha=0.6, s=2, label=label)
            
            # Styling
            ax.set_xlabel('UMAP 1', fontsize=12)
            ax.set_ylabel('UMAP 2', fontsize=12)
            
            # Create title based on filters
            title_parts = []
            if filters['tcell_subtype'] != 'all':
                title_parts.append(f"T-cell: {filters['tcell_subtype']}")
            if filters['donor_type'] != 'all':
                title_parts.append(f"Donor: {filters['donor_type']}")
            if filters['time_point'] != 'all':
                title_parts.append(f"Time: {filters['time_point']}")
            if filters['tissue_organ'] != 'all':
                title_parts.append(f"Tissue: {filters['tissue_organ']}")
            
            if title_parts:
                title = f"Target Selection: {', '.join(title_parts)}"
            else:
                title = "Target Selection: All Cell Populations"
            
            ax.set_title(title, fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            
            # Set consistent axis limits for better target selection
            ax.set_xlim(-10, 10)
            ax.set_ylim(-10, 10)
            
            # Remove axes ticks for cleaner look
            ax.set_xticks([])
            ax.set_yticks([])
            
            # Add legend
            # ax.legend(bbox_to_anchor=(1.05, 0.5), loc='center left')
            ax.legend(loc='lower right')
            
            # Add instruction text
            ax.text(0.02, 0.98, 'Click anywhere to select target area', 
                   transform=ax.transAxes, fontsize=10, 
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8),
                   verticalalignment='top')
            
            plt.tight_layout()
            
            # Save to bytes buffer
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
            img_buffer.seek(0)
            plt.close()
            
            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'image/png')
            self.send_header('Content-Length', str(len(img_buffer.getvalue())))
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            
            self.wfile.write(img_buffer.getvalue())
            
        except Exception as e:
            print(f"Error generating optimize UMAP image: {e}")
            self.send_error(500, f"Error generating optimize UMAP image: {str(e)}")
    
    def serve_model_environment_histogram(self, path, query_string):
        """Generate and serve a histogram showing gene expression data from actual AnnData objects."""
        try:
            import scanpy as sc
            import pandas as pd
            
            # Parse query parameters
            query_params = urllib.parse.parse_qs(query_string)
            
            model_type = query_params.get('modelType', ['all'])[0]
            gene_idx = int(query_params.get('gene_idx', ['0'])[0])
            filters = {}
            selected_genes = []
            
            if 'filters' in query_params:
                try:
                    filters = json.loads(query_params['filters'][0])
                except:
                    filters = {}
            
            if 'selectedGenes' in query_params:
                try:
                    selected_genes = json.loads(query_params['selectedGenes'][0])
                except:
                    selected_genes = []
            
            print(f"[INFO] Model/Environment histogram request - Model: {model_type}, Gene_idx: {gene_idx}, Filters: {filters}")
            
            # Load highly variable genes list to get gene name
            hvg_path = self.data_root / "highly_variable_genes_list.json"
            if not hvg_path.exists():
                raise FileNotFoundError(f"highly_variable_genes_list.json not found at {hvg_path}")
            
            with open(hvg_path, 'r') as f:
                gene_list = json.load(f)
            
            if gene_idx >= len(gene_list):
                raise IndexError(f"Gene index {gene_idx} out of range (max: {len(gene_list)-1})")
            
            gene_name = gene_list[gene_idx]
            
            # Check if h5ads_unified_genes directory exists
            h5ads_dir = self.data_root / "h5ads_unified_genes"
            if not h5ads_dir.exists():
                raise FileNotFoundError(f"h5ads_unified_genes directory not found at {h5ads_dir}")
            
            # Filter data objects based on filters
            filtered_data_objects = []
            for repo in self.datasets:
                for data_obj in repo.get('data_objects', []):
                    # Apply filters
                    matches = True
                    
                    if filters.get('t_cell_subtype') and filters['t_cell_subtype'] != 'all':
                        if data_obj.get('t_cell_subtype') != filters['t_cell_subtype']:
                            matches = False
                    
                    if filters.get('donor_type') and filters['donor_type'] != 'all':
                        if data_obj.get('donor_type') != filters['donor_type']:
                            matches = False
                    
                    if filters.get('time_point') and filters['time_point'] != 'all':
                        if data_obj.get('time_point') != filters['time_point']:
                            matches = False
                    
                    if filters.get('location') and filters['location'] != 'all':
                        if data_obj.get('location') != filters['location']:
                            matches = False
                    
                    if matches:
                        filtered_data_objects.append(data_obj)
            
            if not filtered_data_objects:
                # No matching data objects, create empty plot
                fig, ax = plt.subplots(figsize=(8, 6))
                ax.text(0.5, 0.5, 'No data objects match the current filters', 
                       transform=ax.transAxes, ha='center', va='center', fontsize=14)
                ax.set_title(f"Gene: {gene_name} (index {gene_idx}) | Filters: {filters}", 
                           fontsize=12, fontweight='bold')
            else:
                # Create subplots for each data object
                n_objects = len(filtered_data_objects)
                ncols = min(3, n_objects)
                nrows = (n_objects + ncols - 1) // ncols
                
                fig, axes = plt.subplots(nrows, ncols, figsize=(5*ncols, 4*nrows))
                
                # Handle single subplot case
                if n_objects == 1:
                    axes = [axes]
                elif nrows == 1:
                    axes = axes if hasattr(axes, '__len__') else [axes]
                else:
                    axes = axes.flatten()
                
                for i, data_obj in enumerate(filtered_data_objects):
                    ax = axes[i]
                    
                    # Get the h5ad filename from anndata_object.h5ad_path
                    h5ad_path_full = data_obj.get('anndata_object', {}).get('h5ad_path')
                    if not h5ad_path_full:
                        raise ValueError(f"No h5ad_path found in data object {i}: {data_obj}")
                    
                    # Extract just the filename
                    h5ad_filename = Path(h5ad_path_full).name
                    
                    # Construct path to the unified h5ad file
                    unified_h5ad_path = h5ads_dir / h5ad_filename
                    
                    if not unified_h5ad_path.exists():
                        raise FileNotFoundError(f"Unified h5ad file not found at {unified_h5ad_path}")
                    
                    # Load the AnnData object
                    print(f"[INFO] Loading AnnData from {unified_h5ad_path}")
                    adata = sc.read_h5ad(unified_h5ad_path)
                    
                    # Check if gene exists in the data
                    if gene_name not in adata.var_names:
                        raise ValueError(f"Gene '{gene_name}' not found in AnnData object {h5ad_filename}")
                    
                    # Extract expression data for the gene
                    gene_expression = adata[:, gene_name].X
                    
                    # Convert to dense array if sparse
                    if hasattr(gene_expression, 'toarray'):
                        gene_expression = gene_expression.toarray()
                    
                    # Flatten to 1D array
                    expression_data = gene_expression.flatten()
                    
                    # Create histogram
                    n_bins = min(30, max(50, len(expression_data) // 100))
                    counts, bins, patches = ax.hist(expression_data, bins=n_bins, 
                                                  alpha=0.7, color='steelblue', edgecolor='black')
                    
                    # Create subplot title with key info
                    title_parts = []
                    if data_obj.get('t_cell_subtype'):
                        title_parts.append(data_obj['t_cell_subtype'])
                    if data_obj.get('perturbation_type'):
                        title_parts.append(data_obj['perturbation_type'])
                    if data_obj.get('donor_type'):
                        title_parts.append(data_obj['donor_type'])
                    
                    subplot_title = ' | '.join(title_parts) if title_parts else f"Data Object {i+1}"
                    ax.set_title(subplot_title, fontsize=10, fontweight='bold')
                    ax.set_yscale('log')
                    ax.set_xlabel('Expression Level', fontsize=9)
                    ax.set_ylabel('Frequency', fontsize=9)
                    ax.grid(True, alpha=0.3)
                    
                    # Add statistics
                    mean_val = np.mean(expression_data)
                    std_val = np.std(expression_data)
                    n_cells = len(expression_data)
                    ax.text(0.02, 0.98, f'μ={mean_val:.2f}\nσ={std_val:.2f}\nn={n_cells}', 
                           transform=ax.transAxes, fontsize=8, 
                           bbox=dict(boxstyle="round,pad=0.2", facecolor='white', alpha=0.8),
                           verticalalignment='top')
                
                # Hide unused subplots
                for i in range(n_objects, len(axes)):
                    axes[i].set_visible(False)
                
                # Create comprehensive suptitle
                filter_parts = []
                if filters.get('t_cell_subtype') and filters['t_cell_subtype'] != 'all':
                    filter_parts.append(f"T-cell: {filters['t_cell_subtype']}")
                if filters.get('donor_type') and filters['donor_type'] != 'all':
                    filter_parts.append(f"Donor: {filters['donor_type']}")
                if filters.get('time_point') and filters['time_point'] != 'all':
                    filter_parts.append(f"Time: {filters['time_point']}")
                if filters.get('location') and filters['location'] != 'all':
                    filter_parts.append(f"Tissue: {filters['location']}")
                
                filter_str = ', '.join(filter_parts) if filter_parts else 'All conditions'
                suptitle = f"Gene: {gene_name} (index {gene_idx}) | Filters: {filter_str} | {n_objects} data objects"
                fig.suptitle(suptitle, fontsize=14, fontweight='bold')
            
            plt.tight_layout()
            
            # Save to bytes buffer
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
            img_buffer.seek(0)
            plt.close()
            
            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'image/png')
            self.send_header('Content-Length', str(len(img_buffer.getvalue())))
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            
            self.wfile.write(img_buffer.getvalue())
            
        except Exception as e:
            print(f"[ERROR] Error generating model/environment histogram: {e}")
            self.send_error(500, f"Error generating histogram: {str(e)}")
            raise  # Re-raise the exception to exit
    
    def log_message(self, format, *args):
        """Override to provide cleaner logging."""
        print(f"[{self.date_time_string()}] {format % args}")

class ReusableHTTPServer(http.server.HTTPServer):
    def server_bind(self):
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        super().server_bind()

def create_handler_class(data_root):
    """Create a handler class with the specified data root."""
    class CustomHandler(InsiteHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            # Store data root path first
            self.data_root = Path(data_root) if data_root else Path(__file__).parent.parent / "website" / "data"
            
            # Load datasets after data_root is set
            self.datasets = self._load_datasets()
            
            # Call parent constructor properly
            super().__init__(*args, data_root=data_root, **kwargs)
    return CustomHandler
        
def main():
    """Start the development server."""
    parser = argparse.ArgumentParser(description='INSITE development server')
    parser.add_argument('--data-root', '-d', 
                       help='Root directory containing datasets.json and genes.json',
                       default=None)
    parser.add_argument('--port', '-p', type=int, default=8000,
                       help='Port to run the server on (default: 8000)')
    
    args = parser.parse_args()
    
    # Determine data root directory
    if args.data_root:
        data_root = Path(args.data_root).resolve()
    else:
        data_root = Path(__file__).parent.parent / "website" / "data"
    
    # Check if website directory exists
    website_dir = Path(__file__).parent.parent / "website"
    if not website_dir.exists():
        print(f"Error: Website directory not found at {website_dir}")
        sys.exit(1)
    
    # Check if data root exists
    if not data_root.exists():
        print(f"Error: Data root directory not found at {data_root}")
        sys.exit(1)
    
    # Check if datasets.json exists in data root
    datasets_path = data_root / "datasets.json"
    if not datasets_path.exists():
        print(f"Warning: datasets.json not found at {datasets_path}")
    
    print(f"Starting INSITE development server...")
    print(f"Serving files from: {website_dir}")
    print(f"Data root: {data_root}")
    print(f"Server running at: http://localhost:{args.port}")
    print(f"Dynamic UMAP images available at: /images/explore/umaps/")
    print(f"Dynamic volcano plots available at: /images/explore/volcanos/")
    print(f"Dynamic predict UMAP images available at: /images/predict/umaps/")
    print(f"Dynamic model/environment histograms available at: /images/predict/histograms/")
    print(f"Dynamic optimize UMAP images available at: /images/optimize/umaps/")
    print(f"Data files served from: {data_root}")
    print("Press Ctrl+C to stop the server")
    
    try:
        handler_class = create_handler_class(data_root)
        with ReusableHTTPServer(("", args.port), handler_class) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    except Exception as e:
        print(f"Server error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
