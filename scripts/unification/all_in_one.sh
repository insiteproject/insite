python convert_to_schema.py # --> creates datasets.json and h5ads
python analyze_gene_overlap_and_unify_genes_in_h5ads.py . # (creates h5ads_unified_genes)
./subsample_and_umap.py --subsample_ratio 0.1 . --output datasets.json # (adds "ubsampled_umap" key, is based on h5ads_unified_genes)
./find_highly_variable_genes.py . --subsample 0.1 -n 100 # (creates highly_variable_genes_list.json)
./add_mean_expression.py . --output datasets.json # (adds "mean_expression_profile" which is a list of [[mean,std]] for each gene in highly_variable_genes_list.json)
./add_pseudobulk.py . --output datasets.json
cp highly_variable_genes_list.json datasets.json ../insite/website/data/
./genearte_icp_model.py .