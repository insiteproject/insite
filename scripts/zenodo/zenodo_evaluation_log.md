# Zenodo Record Evaluation Log

Generated on: Sat Sep  6 13:41:16 BST 2025

## Record 1

**Zenodo Link:** https://zenodo.org/api/records/8140861

**Title:** Data used in the study "mRNA vaccination boosts spike-specific T cell memory and promotes expansion of CD45RAint TEMRA-like CD8+ T cells in COVID-19 recovered individuals"

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data with pre- and post-perturbation comparisons.

From the metadata, I can see:

1. **Study focus**: This is about T cell responses to mRNA vaccination in COVID-19 recovered individuals
2. **Data types mentioned**: "10X Cell Ranger outputs, bulk TCR sequencing data, and T cell functional (ICS) data"
3. **Perturbation**: mRNA vaccination (this is a perturbation)
4. **Comparison potential**: The study examines responses "to mRNA vaccination" which implies pre- and post-vaccination comparisons

Key observations:
- The mention of "10X Cell Ranger outputs" strongly suggests single-cell RNA-seq data (10X Genomics is a standard platform for scRNA-seq)
- mRNA vaccination represents a clear perturbation
- The study design examining vaccination responses would logically include pre- and post-vaccination timepoints
- The title mentions "boosts" and "promotes expansion" which indicates comparative analysis

However, I should note that the description also mentions "bulk TCR sequencing data" and "T cell functional (ICS) data", so this dataset contains multiple data types beyond just scRNA-seq.

The presence of 10X Cell Ranger outputs is a strong indicator of single-cell RNA-seq data, and the vaccination study design would naturally involve pre/post comparisons.

$\boxed{yes}$
```

---

## Record 2

**Zenodo Link:** https://zenodo.org/api/records/11395445

**Title:** Antigen-specific CD4+ T cells exhibit distinct transcriptional phenotypes in the lymph node and blood following vaccination in humans

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Key observations:

1. **Single-cell RNA-seq**: ✓ Yes - The description mentions "single-cell transcriptomics" and keywords include "single-cell" and "10x"

2. **Perturbation comparison**: ✓ Yes - The study compares:
   - Pre- vs post-vaccination states (following BNT162b2 mRNA vaccination)
   - Different time points during the immune response ("varied over time during the GC response")
   - Vaccination vs infection ("Analysis of a separate SARS-CoV-2 infection cohort revealed circulating spike-specific CD4+ T cell profiles distinct from those found following BNT162b2 vaccination")

3. **Type of perturbation**: The perturbation here is vaccination (BNT162b2 mRNA vaccine), which qualifies as a biological perturbation that would alter gene expression profiles

4. **Data availability**: The record includes substantial data files (4.3GB data.zip file) and mentions sample information is available in "data_inventory.csv"

5. **Comparative analysis**: The abstract clearly describes comparing transcriptional phenotypes across different conditions and time points

This record fits the criteria perfectly - it's a single-cell RNA-seq dataset that enables comparison of gene expression profiles before and after a perturbation (vaccination), with additional comparisons between different types of immune stimulation (vaccination vs infection).

$\boxed{yes}$
```

---

## Record 3

**Zenodo Link:** https://zenodo.org/api/records/6803336

**Title:** Single-cell expression and TCR data from CD19-specific CAR T cells in a phase I/II clinical trial

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Single-cell RNA-seq data**: Yes, the description mentions "single-cell transcriptome" sequencing and "10x Genomics' single-cell gene expression" platform.

2. **Perturbation type**: The perturbation here is CAR T cell therapy - patients received CD19-specific CAR T cells as treatment for B-cell acute lymphoblastic leukemia.

3. **Pre- vs Post-perturbation comparison**: Yes, the study explicitly includes:
   - Pre-infusion CAR T cell products (baseline)
   - Post-infusion samples collected at multiple time points (weekly until week 4, then at weeks 6/8, and months 3/6)
   - Both blood and bone marrow samples

4. **Study design**: This is a phase I/II clinical trial tracking CAR T cells over time, which inherently involves comparing pre-treatment baseline with post-treatment responses.

5. **Data availability**: The record contains the actual processed data files (Seurat RDS objects) that would enable such comparisons.

6. **Research focus**: The description specifically mentions tracking "transcriptional signatures of CAR T cell clonotypes throughout the course of treatment" and identifying "molecular patterns leading to potent CAR T cell cytotoxicity."

This record clearly meets all the criteria: it's single-cell RNA-seq data with a clear perturbation (CAR T cell therapy) and includes both pre- and post-perturbation samples that would allow for comparative gene expression analysis.

$\boxed{yes}$
```

---

## Record 4

**Zenodo Link:** https://zenodo.org/api/records/16385794

**Title:** Single cell RNA profiling of blood CD4+ T cells identifies distinct helper and dysfunctional regulatory clusters in children with SLE

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Key observations:

1. **Study type**: This is a study of CD4+ T cells in children with SLE (Systemic Lupus Erythematosus) compared to controls, as indicated by the title "Single cell RNA profiling of blood CD4+ T cells identifies distinct helper and dysfunctional regulatory clusters in children with SLE"

2. **Data content**: The dataset contains Seurat objects from three 10X runs (sorted CD4+ T cells and PBMCs) with R code to reproduce figures.

3. **Comparison type**: This appears to be a case-control study comparing SLE patients vs healthy controls, NOT a perturbation study with pre/post treatment comparisons.

4. **No perturbation mentioned**: There's no indication in the title, description, or file names of any drug treatment, CRISPR editing, small RNA intervention, or other perturbations being applied to cells.

5. **Disease state comparison**: While this does involve comparing different conditions (SLE vs control), it's comparing disease states rather than experimental perturbations applied to the same system.

The study compares cells from children with SLE to controls, but this is a cross-sectional comparison of disease vs healthy states, not a perturbation experiment where the same cells or system are compared before and after an intervention.

$\boxed{no}$
```

---

## Record 5

**Zenodo Link:** https://zenodo.org/api/records/8399409

**Title:** HBV Immunomics 10X data

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

From the description, this dataset contains:
- Single-cell RNA-sequencing (scRNA-seq) data of HBV immune responses
- Blood samples from CHB (chronic hepatitis B) patients and healthy controls
- 55,825 total immune cells and 131,367 sorted HBV-specific, non-naive and PD1+ T cells
- Generated using 10X Genomics platform

The key point is that this is a **case-control study** comparing:
- CHB patients (disease state) vs healthy controls (control state)
- Blood samples vs liver samples (matched samples from same patients)

However, this does not appear to be a perturbation experiment in the sense you're looking for. This is an observational study comparing disease vs healthy states, not an experimental perturbation where cells are treated with drugs, small RNAs, CRISPR, etc. and then compared before and after treatment.

The "perturbation" here is the natural disease state (HBV infection), not an experimental intervention applied to cells that allows tracking of pre- and post-treatment gene expression changes in the same cellular system.

While this dataset does allow comparisons between different conditions (diseased vs healthy), it doesn't provide the experimental perturbation framework you specified where you can observe how the same cellular system responds to applied treatments.

$\boxed{no}$
```

---

## Record 6

**Zenodo Link:** https://zenodo.org/api/records/6325603

**Title:** utility: Collection of Tumor-Infiltrating Lymphocyte Single-Cell Experiments with TCR

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

From the description, this dataset is:
- A collection of tumor-infiltrating lymphocyte (TIL) single-cell experiments with TCR sequencing
- Focused on T cells from tumor samples
- Processed and annotated using standard scRNA-seq workflows
- Contains TCR data paired with gene expression

However, there are several key issues for the specific criteria:

1. **No mention of perturbations**: The description does not mention any drugs, small RNA, CRISPR, or other perturbations being applied to the cells.

2. **No pre/post or control/treatment design**: This appears to be a collection of tumor-infiltrating T cell samples, but there's no indication of experimental conditions comparing before/after treatments or control vs. perturbation conditions.

3. **Observational tumor data**: This seems to be a compilation of TIL samples from various studies, which would be observational data from tumor samples rather than controlled perturbation experiments.

4. **Focus on TCR analysis**: The primary purpose appears to be studying T cell receptor repertoires in the tumor microenvironment, not perturbation responses.

While this is clearly single-cell RNA-seq data and appears to be a valuable resource for studying tumor-infiltrating T cells, it does not meet the specific criteria of having pre- and post-perturbation comparisons or control vs. perturbation experimental designs.

$\boxed{no}$
```

---

## Record 7

**Zenodo Link:** https://zenodo.org/api/records/10028505

**Title:** Secondary Graft Loss After Third-party "Off-The-Shelf" Antigen-Specific T cell Infusion

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation comparison.

Key observations:

1. **Contains single-cell RNA-seq data**: Yes - the description mentions "single-cell gene expression and TCR" data, and there's a Seurat object file (`VST_agg_wTCR_SS.rds`) which is a standard format for single-cell RNA-seq analysis.

2. **Has perturbation**: Yes - this is a study of virus-specific T cell (VST) therapy infusion, which is a therapeutic perturbation.

3. **Allows pre/post comparison**: Yes - the description indicates they have samples from:
   - Post-infusion samples (after perturbation)
   - VST donor samples 
   - VST product samples
   
   The study specifically examines what happened "post-VST infusion" and tracks the expansion of VST donor-derived T cells over time, suggesting temporal sampling that would enable pre/post comparisons.

4. **Files support the analysis**: The dataset includes:
   - Single-cell gene expression data in Seurat format
   - TCR profiling data
   - Bulk repertoire data
   - Flow cytometry data

This record clearly meets the criteria: it's a single-cell RNA-seq dataset studying the effects of a therapeutic perturbation (VST infusion) with samples that allow comparison of pre- and post-perturbation states.

$\boxed{yes}$
```

---

## Record 8

**Zenodo Link:** https://zenodo.org/api/records/8399475

**Title:** HBV Immunomics 10X and Smart-seq2 integrated data

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to determine if it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Let me analyze the key aspects:

1. **Single-cell RNA-seq**: ✓ Yes, the description clearly states this is "single-cell RNA-sequencing (scRNA-seq) dataset" using both 10X Genomics and Smart-seq2 protocols.

2. **Perturbation comparison**: ✗ This appears to be a comparative study between CHB (chronic hepatitis B) patients and healthy controls, not a perturbation study. The description mentions:
   - "CHB and healthy controls" 
   - "blood and liver tissue" comparisons
   - Focus on "HBV-related immune exhaustion"
   - "T cell responses in patients"

This is a disease vs healthy control comparison study, not a perturbation experiment where the same cells/samples are compared before and after treatment with drugs, CRISPR, small RNA, etc. The comparison here is between different patient populations (diseased vs healthy), which is a cross-sectional study design rather than a perturbation study design.

While this dataset might be valuable for understanding immune responses in hepatitis B, it does not fit the criteria of having pre/post-perturbation or control/perturbation comparisons within the same experimental system.

$\boxed{no}$
```

---

## Record 9

**Zenodo Link:** https://zenodo.org/api/records/12794202

**Title:** scTCR-seq analysis of CD8+ T cells

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation or control vs perturbation gene expression profiles.

Let me analyze the key elements:

1. **Data type**: The record is titled "scTCR-seq analysis of CD8+ T cells" and mentions "single-cell TCR sequencing combined with scRNA-seq" - so it does contain single-cell RNA-seq data.

2. **Comparison setup**: The description states they conducted the analysis "on CD8+ T cells infiltrating liver metastases from *Ccr2^GFP/WT* background or *Ccr2^GFP/GFP* background."

3. **Perturbation type**: This appears to be comparing two different genetic backgrounds - *Ccr2^GFP/WT* (heterozygous) vs *Ccr2^GFP/GFP* (homozygous knockout). The *Ccr2^GFP/GFP* represents a genetic perturbation where CCR2 is knocked out.

4. **Files**: The record contains relevant data files including "CD8T.rds" and "Immune.rds" which likely contain the processed single-cell data.

5. **Purpose**: The study aims "to investigate whether a higher ratio of KC-derived LMAMs could change T cell population" by comparing these two genetic backgrounds.

This represents a genetic perturbation study (CCR2 knockout vs control) using single-cell RNA-seq data on CD8+ T cells, which fits the criteria for comparing control vs perturbation gene expression profiles.

$\boxed{yes}$
```

---

## Record 10

**Zenodo Link:** https://zenodo.org/api/records/10559456

**Title:** Exploratory trajectory inference reveals convergent lineages for CD8 T cells in chronic LCMV infection

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- and post-perturbation comparisons.

From the description, this study focuses on CD8 T cell exhaustion during chronic LCMV (lymphocytic choriomeningitis virus) infection. The key points are:

1. **Single-cell RNA-seq**: ✓ Yes, explicitly mentioned as "high-resolution scRNAseq time-series analysis"

2. **Perturbation context**: The perturbation here is the chronic LCMV infection itself, which causes CD8 T cells to transition from normal state to an "exhausted" state characterized by "impaired effector functions and expression of co-inhibitory receptors"

3. **Pre- vs Post-perturbation comparison**: ✓ Yes, the study tracks cells "from the beginning of infection to established exhaustion" - this provides both pre-infection (beginning) and post-perturbation (established exhaustion) states

4. **Time-series data**: The description mentions "time-series analysis" which suggests multiple time points are captured, allowing for temporal comparison of gene expression profiles

5. **Files**: The dataset contains multiple .h5ad files (standard single-cell analysis format) with different annotations and analyses, indicating processed single-cell RNA-seq data

The chronic viral infection serves as the perturbation that drives T cells from their initial state into exhaustion, and the time-series design captures this transition, making it possible to compare gene expression profiles before and after this biological perturbation.

$\boxed{yes}$
```

---

## Record 11

**Zenodo Link:** https://zenodo.org/api/records/12611325

**Title:** Influenza vaccination stimulates maturation of the human T follicular helper cell response

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation comparison.

**Key observations:**

1. **Contains single-cell RNA-seq data**: Yes - the description mentions "single-cell gene expression" in keywords and contains Seurat objects (standard scRNA-seq analysis format)

2. **Has perturbation**: Yes - influenza vaccination serves as the perturbation

3. **Allows pre/post comparison**: Yes - the description mentions "B cell subset frequencies in the lymph node by time point" and references to "year 1 and year 2" samples, clearly indicating temporal sampling around vaccination

4. **Data format**: Contains processed Seurat objects (.rds files) with integrated T cells, which is exactly what would be needed for comparative analysis

5. **Biological relevance**: Studies T follicular helper cell response to vaccination, which is a classic perturbation study design

The record clearly contains single-cell RNA-seq data from a vaccination study with temporal sampling that would allow comparison of pre- and post-vaccination gene expression profiles. The presence of time-series data ("by time point") and multi-year sampling confirms this enables the desired comparative analysis.

$\boxed{yes}$
```

---

## Record 12

**Zenodo Link:** https://zenodo.org/api/records/8399458

**Title:** HBV Immunomics Smart-seq2 data

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- and post-perturbation or control vs perturbation comparisons.

From the description, this dataset contains:
- Single-cell RNA-sequencing data of HBV immune responses
- Blood samples from chronic hepatitis B (CHB) patients and healthy controls
- 55,825 total immune cells and 131,367 sorted HBV-specific, non-naive and PD1+ T cells
- Data from both 10X Genomics platform and Smart-seq2 protocol
- This particular record contains only the Smart-seq2 data

The key comparison here is between CHB patients and healthy controls. However, this is comparing disease state vs healthy state, not a controlled perturbation experiment. The study is observational, comparing immune cell profiles between patients with chronic hepatitis B infection versus healthy individuals.

While this does involve a comparison between two conditions (CHB vs healthy), it doesn't involve an experimental perturbation (drug treatment, CRISPR, small RNA, etc.) applied to the same system. Instead, it's comparing different patient populations - one with a chronic viral infection and one without.

This type of disease vs control comparison is fundamentally different from the perturbation studies you're looking for, where the same cells or similar systems are compared before and after a specific experimental intervention.

$\boxed{no}$
```

---

## Record 13

**Zenodo Link:** https://zenodo.org/api/records/8180343

**Title:** Causal identification of single-cell experimental perturbation effects with CINEMA-OT

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

Key observations:

1. **Title and Description**: The record is about "CINEMA-OT" - a method for analyzing single-cell perturbation effects. The description explicitly mentions "experimental perturbations at single-cell resolution" and "treatment effects at the single-cell level."

2. **Specific Datasets**: The description mentions two newly-generated datasets:
   - Rhinovirus and cigarette smoke-exposed airway organoids
   - Combinatorial cytokine stimulation of immune cells

3. **File Analysis**: Looking at the files, I can see:
   - Multiple condition-specific files: `041719_RV_filtered_feature_bc_matrix.zip` (rhinovirus), `041719_CSE_filtered_feature_bc_matrix.zip` (cigarette smoke extract), `041719_MOCK_filtered_feature_bc_matrix.zip` (mock/control), and `041719_RVCSE_filtered_feature_bc_matrix.zip` (combined treatment)
   - Various H1D2, H1D7, H2D2, H2D7, H3D2, H3D7 files (likely different donors/timepoints)
   - Integrated datasets in h5ad format (Scanpy objects)

4. **Perturbation Types**: The data includes:
   - Viral infection (rhinovirus) 
   - Chemical exposure (cigarette smoke)
   - Cytokine stimulation
   - Mock controls for comparison

5. **Data Format**: The files include both 10x format count matrices and preprocessed Scanpy objects, which are standard for scRNA-seq analysis.

This record clearly contains single-cell RNA-seq data with multiple perturbation conditions and appropriate controls, making it suitable for comparing pre/post or control vs perturbation gene expression profiles.

$\boxed{yes}$
```

---

## Record 14

**Zenodo Link:** https://zenodo.org/api/records/7785755

**Title:** Celluloepidemiology: a novel paradigm for quantifying infectious disease dynamics through T-cell modelling on a population level

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre/post or control/perturbation comparisons.

Key observations:

1. **Data type**: The description clearly states this is "T-cell receptor sequencing (TCR-seq)" performed on enriched CD8+ T-cells, not single-cell RNA-seq (scRNA-seq). TCR-seq focuses on T-cell receptor sequences, which is fundamentally different from gene expression profiling.

2. **Analysis method**: The data was processed using MiXCR for "TCR clonotype annotation," which is specific to TCR sequence analysis, not gene expression analysis.

3. **Study focus**: The title and description indicate this is about "celluloepidemiology" and modeling infectious disease dynamics through T-cell analysis at a population level, not about perturbation studies comparing gene expression.

4. **No perturbation context**: There's no mention of any experimental perturbations (drugs, CRISPR, small RNA, etc.) or control vs treatment comparisons in the description.

While this dataset involves T-cells and could potentially be valuable for immunological studies, it does not meet the specific criteria requested: single-cell RNA-seq data enabling pre/post or control/perturbation gene expression profile comparisons.

$\boxed{no}$
```

---

## Record 15

**Zenodo Link:** https://zenodo.org/api/records/13646014

**Title:** A single-cell atlas of multiple myeloma disease evolution

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Let me analyze the key aspects:

**What this record contains:**
- Single-cell RNA-seq data from multiple myeloma patients
- Data from patients with different disease states: multiple myeloma, precursor diseases (MGUS and SMM), and non-cancer controls
- Integrated data from bone marrow and peripheral blood samples
- T cell focused analysis with TCR data

**What I'm looking for:**
- Pre- vs post-perturbation comparisons (drug treatment, CRISPR, small RNA, etc.)
- Control vs perturbation experimental design

**Analysis:**
This appears to be a disease progression/natural history study comparing different patient populations (healthy controls, precursor disease states, and active multiple myeloma). While it does have "controls" (non-cancer patients), this is not the type of perturbation study I'm looking for. 

The comparisons here are:
- Healthy vs disease states (natural disease progression)
- Different stages of myeloma progression

This is NOT:
- Experimental perturbation (drugs, CRISPR, etc.)
- Pre/post treatment comparisons
- Controlled intervention studies

The record focuses on disease evolution and natural progression rather than experimental perturbations or interventions.

$\boxed{no}$
```

---

## Record 16

**Zenodo Link:** https://zenodo.org/api/records/15638326

**Title:** Anti-HER2/neu TCR-T Cells in Action: Linking Transcriptional Signatures, Secretomics, and In Vivo Tumor Suppression

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Single-cell RNA-seq data**: Yes, confirmed by:
   - Keywords include "scRNA-seq"
   - Description mentions "scRNAseq was performed using the BD Rhapsody™ System"
   - Files are named with format suggesting single-cell data

2. **Perturbation present**: Yes, this involves a genetic perturbation:
   - T cells are transduced with lentiviral particles encoding anti-HER2/neu TCR
   - This is a genetic modification that would alter gene expression profiles

3. **Control vs perturbation comparison possible**: Yes, there are two distinct conditions:
   - **Control group**: "LV-neg T cells" (non-transfected T cells) - file: "LV-neg_T-cells_DBEC_MolsPerCell.csv"
   - **Perturbation group**: "anti-HER2/neu T cells" (transfected cells) - file: "anti-HER2_T-cells_DBEC_MolsPerCell.csv"

4. **Data files present**: Two CSV files containing processed single-cell expression data (MolsPerCell format), one for each condition.

This record clearly provides single-cell RNA-seq data comparing control T cells (LV-neg) versus genetically modified T cells (anti-HER2/neu TCR transduced), which directly fits the criteria for comparing control vs perturbation gene expression profiles.

$\boxed{yes}$
```

---

## Record 17

**Zenodo Link:** https://zenodo.org/api/records/7392105

**Title:** A single-cell transcriptional gradient in human cutaneous memory T cells restricts Th17/Tc17 identity

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

From the description, this record contains:

1. **Single-cell RNA-seq data**: Yes, it explicitly mentions "scRNA-seq libraries" and contains Seurat objects (.rds files)

2. **Pre/post or control vs perturbation comparisons**: Yes, it contains two relevant datasets:
   - **Treatment comparison**: "3 human psoriatic skin samples before and after tildrakizumab treatment" - this is a clear pre/post treatment comparison
   - **Disease vs control**: "8 human psoriatic skin samples and 7 healthy control skin samples" - this allows control vs disease state comparison
   - **CRISPR perturbation**: "bulk RNAseq data generated from CRISPR-Cas9 knockout of ZFP36L2 in human CD4 T cells" - though this is bulk RNA-seq, not single-cell

The key dataset for the criteria is the tildrakizumab treatment data, which provides before/after drug treatment comparisons at the single-cell level. Tildrakizumab is a therapeutic antibody drug used to treat psoriasis, so this represents a clear pharmacological perturbation with pre/post comparison capability.

The record also includes the processed Seurat objects, making the data readily analyzable for comparing gene expression profiles before and after perturbation.

$\boxed{yes}$
```

---

## Record 18

**Zenodo Link:** https://zenodo.org/api/records/7885745

**Title:** Integrated single-cell profiling dissects cell-state-specific enhancer landscapes of human tumor-infiltrating CD8+ T cells_Supplemental_Data

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- and post-perturbation comparisons.

Let me analyze the key aspects:

1. **Data Type**: This record contains single-cell chromatin accessibility data (ATAC-seq), not single-cell RNA-seq. The keywords include "single-cell ATAC-seq" and "chromatin accessibility", and the files are primarily chromatin-related matrices (peakmatrix, tilematrix, fragments).

2. **Study Focus**: The study examines "cell-state-specific enhancer landscapes of human tumor-infiltrating CD8+ T cells" and focuses on chromatin profiling of different T cell states (functional vs dysfunctional).

3. **Perturbation Element**: The abstract mentions "targeting non-coding regulatory elements with potent CRISPR activators and repressors" for validation, which suggests some perturbation experiments were conducted.

4. **RNA-seq Component**: While the abstract mentions "integrating single-cell chromatin accessibility with single-cell RNA-seq data," the files in this Zenodo record appear to be primarily chromatin accessibility data (ATAC-seq), not the RNA-seq component.

The key issue is that this record does not contain single-cell RNA-seq data - it contains single-cell ATAC-seq (chromatin accessibility) data. While the original study may have included RNA-seq data and perturbation experiments, this particular Zenodo record is focused on the chromatin accessibility component.

Since the requirement specifically asks for "single-cell RNA-seq" data, and this record contains ATAC-seq data instead, it should not be shortlisted.

$\boxed{no}$
```

---

## Record 19

**Zenodo Link:** https://zenodo.org/api/records/13904077

**Title:** scRNA-seq dataset from "Glucose deprivation and identification of TXNIP as an immunometabolic modulator of T cell activation in cancer"

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Single-cell RNA-seq**: ✓ Yes, this is clearly scRNA-seq data using 10x Chromium Single-Cell 3' v3.1 protocol

2. **Perturbation comparison**: ✓ Yes, the dataset includes multiple comparison scenarios:
   - **Glucose perturbation**: High glucose (11 mM) vs low glucose (1 mM) conditions
   - **T cell activation perturbation**: Anti-CD3/anti-CD28 treated vs paired untreated CD4+ T cells
   - **MLR (Mixed Lymphocyte Reaction)** samples under different glucose conditions

3. **Control vs treatment design**: ✓ The description explicitly mentions "paired untreated CD4+ T cells samples" compared to treated samples, indicating proper control/treatment comparisons

4. **Data availability**: ✓ Contains a large RDS file (2.8GB) which appears to be processed Seurat object containing the analyzed data

5. **Experimental design**: The description indicates cells were processed through multiplexing protocols with equal numbers of cells per sample, suggesting well-controlled experimental conditions

This dataset clearly enables pre/post-perturbation comparisons with glucose deprivation as the main perturbation, plus T cell activation as an additional perturbation. The data appears to be properly processed and ready for comparative analysis.

$\boxed{yes}$
```

---

## Record 20

**Zenodo Link:** https://zenodo.org/api/records/15827759

**Title:** γδ T Cell Phenoscaping Reveals Multimodal Cytotoxicity Overcomes Cellular Therapy Immunomodulation

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Single-cell RNA-seq data**: ✓ Yes - The description mentions "single-cell phenoscaping analysis" and the file is a "processed scRNA-seq Scanpy AnnData object" (merged_PDOmono_filtered_adata.h5ad)

2. **Perturbation present**: ✓ Yes - The study involves multiple perturbations:
   - IL-15Rα-IL-15 fusion protein (stIL15)-engineered γδ T cells
   - B7-H3-targeted ADCC treatment
   - Comparison of "unmodified γδ T cells" vs engineered versions

3. **Pre/post or control vs treatment comparison**: ✓ Yes - The description clearly indicates:
   - Comparison between "unmodified γδ T cells" (control) and "stIL15-engineered γδ T cells" (perturbation)
   - Analysis of how cancer cells "reciprocally re-wire γδ T cell PTM signal networks" in response to treatment
   - Systematic analysis of ">1,000 Vγ9Vδ2 T cell and colorectal cancer (CRC) patient-derived organoid (PDO) cultures"

4. **Gene expression profiling**: ✓ Yes - The study analyzes "post-translational modification (PTM) signalling, cell-cycle, apoptosis, and T cell immunophenotypes" which indicates comprehensive gene expression analysis

This record contains single-cell RNA-seq data from a systematic study comparing control (unmodified) vs perturbed (engineered) T cells, with analysis of how these perturbations affect gene expression profiles and cellular responses.

$\boxed{yes}$
```

---

## Record 21

**Zenodo Link:** https://zenodo.org/api/records/14251447

**Title:** Multi-Omic Single-Cell Dissection of Leukemic T-Cell Lymphoma Following CAR T-Cell Therapy

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Key observations:

1. **Title and context**: "Multi-Omic Single-Cell Dissection of Leukemic T-Cell Lymphoma Following CAR T-Cell Therapy"

2. **Perturbation type**: CAR T-cell therapy is clearly a therapeutic perturbation/intervention

3. **Timeline indication**: The phrase "Following CAR T-Cell Therapy" suggests temporal data collection after treatment, which implies there should be pre- and post-treatment comparisons

4. **Single-cell data**: The files include Seurat objects ("seurat_harmony.Rds", "seurat_harmony_t.Rds") which are standard formats for single-cell RNA-seq analysis

5. **Multi-omic approach**: The title mentions "Multi-Omic Single-Cell" which typically includes scRNA-seq as a component

6. **Study design**: This appears to be a clinical study examining leukemic T-cell lymphoma patients treated with CAR T-cell therapy, which would naturally involve before/after treatment comparisons to assess therapeutic efficacy

The study design strongly suggests this dataset contains single-cell RNA-seq data comparing samples before and after CAR T-cell therapy treatment, which directly fits the criteria for pre- vs post-perturbation analysis.

$\boxed{yes}$
```

---

## Record 22

**Zenodo Link:** https://zenodo.org/api/records/10869332

**Title:** Identification of clinically relevant T cell receptors for personalized T cell therapy using combinatorial algorithms

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Key observations:

1. **Contains scRNA-seq data**: Yes, the description clearly states "Single-cell RNA (scRNA) and single-cell TCR (scTCR)-sequencing data"

2. **Perturbation context**: The study is about "personalized T cell therapy" and "clinically relevant T cell receptors." This suggests it's related to T cell therapy, which would involve some form of treatment/perturbation.

3. **Patient data**: Contains data from patients 11, 12, and 14, which suggests clinical samples that could potentially include pre/post treatment comparisons.

4. **Study focus**: The title mentions "personalized T cell therapy" which typically involves analyzing T cell responses before and after treatment interventions.

However, there are some limitations in the available information:

- The description doesn't explicitly state whether there are pre/post treatment timepoints or control vs treated conditions
- It's not entirely clear what specific perturbation is being studied
- The description focuses more on the technical aspects (scRNA-seq and scTCR-seq methodology) rather than experimental design

Given that this appears to be a clinical study involving T cell therapy (which inherently involves perturbations/treatments) and contains single-cell RNA-seq data from multiple patients, there's a reasonable likelihood that it contains the type of comparative data being sought. The clinical context strongly suggests some form of treatment comparison.

Since false negatives are tolerable and this has strong indicators of being relevant (clinical T cell therapy study with scRNA-seq data), I should include it.

$\boxed{yes}$
```

---

## Record 23

**Zenodo Link:** https://zenodo.org/api/records/13971562

**Title:** Single-cell RNA-Seq and TCR-Seq analysis of PD-1+ CD8+ T-cells responding to anti-PD-1 and anti-PD-1/CTLA-4 immunotherapy in melanoma

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation comparison.

Key observations:

1. **Single-cell RNA-seq**: ✅ Yes, this is clearly single-cell RNA-seq data using 10x Genomics technology.

2. **Perturbation type**: ✅ The perturbation is immunotherapy treatment (anti-PD-1 monotherapy and anti-PD-1/CTLA-4 combination therapy) in melanoma patients.

3. **Pre- vs Post-perturbation comparison**: ✅ The description explicitly states data was collected "at baseline and after the first cycle of therapy." The hashtag antibody labels clearly show this structure:
   - M1_base_monotherapy vs M1_post_monotherapy
   - M2_base_monotherapy vs M2_post_monotherapy  
   - M3_base_monotherapy vs M3_post_monotherapy
   - C1_base_combined_therapy vs C1_post_combined_therapy
   - C2_base_combined_therapy vs C2_post_combined_therapy
   - C3_base_combined_therapy vs C3_post_combined_therapy

4. **Data availability**: ✅ The record contains the necessary data files including:
   - Filtered feature barcode matrices (gene expression data)
   - TCR sequencing data
   - Processed Seurat objects
   - Metadata

This dataset perfectly fits the criteria as it provides single-cell RNA-seq data from the same patients before and after immunotherapy treatment, allowing for direct comparison of gene expression profiles pre- and post-perturbation.

$\boxed{yes}$
```

---

## Record 24

**Zenodo Link:** https://zenodo.org/api/records/13879752

**Title:** Pan-Cancer T cell atlas from "The combined use of scRNA-seq and network propagation highlights key features of pan-cancer Tumor-Infiltrating T cells" (https://doi.org/10.1371/journal.pone.0315980)

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Key observations from the record:

1. **Data Type**: This is indeed single-cell RNA-seq data - a "Pan-Cancer T cell atlas"

2. **Study Design**: The description clearly states the data were collected with specific criteria including "treatment-naïve patients" - this is a critical point that indicates NO treatment/perturbation was applied

3. **Sample Types**: The data includes "tumor and blood samples" - this suggests comparison between different tissue environments, but not perturbation studies

4. **Data Sources**: References published datasets (GSE140228, GSE139555, GSE155698, GSE121636, and GSE139324) from treatment-naïve patients

5. **Study Focus**: The methodology describes T cell subtype identification and characterization across different cancer types and tissue locations, but there's no mention of any perturbations (drugs, CRISPR, small RNA, etc.)

The key disqualifying factor is that this dataset explicitly focuses on "treatment-naïve patients," which means these patients had not received any therapeutic interventions. This directly contradicts the requirement for pre/post-perturbation or control/perturbation comparisons.

While this is valuable single-cell RNA-seq data for studying T cell biology across cancers, it does not provide the perturbation comparison capability that is specifically requested.

$\boxed{no}$
```

---

## Record 25

**Zenodo Link:** https://zenodo.org/api/records/14372434

**Title:** Single-Cell Transcriptome/VDJ from Parkinson peripheral immune cells

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation or control vs perturbation gene expression profiles.

Let me analyze the key aspects:

**What this record contains:**
- Single-cell RNA-seq data from human peripheral blood mononuclear cells (PBMCs)
- Samples from different groups: 10 healthy controls, 14 Parkinson's disease (PD) patients, 3 multiple system atrophy (MSA) patients, and 3 progressive supranuclear palsy (PSP) patients
- The data appears to be processed and annotated (files: "scPD_AllCells_Annotated.rds" and "VDJ_AllCells_Annotated.rds")

**What this record does NOT contain:**
- This is a disease comparison study, not a perturbation study
- There is no mention of any experimental perturbations (drugs, small RNA, CRISPR, etc.)
- The comparison is between disease states vs healthy controls, not pre/post perturbation within the same system
- No indication that cells were treated with any agents and then compared before/after treatment

**Assessment:**
This record represents a case-control study comparing disease states (Parkinson's, MSA, PSP) against healthy controls. While it does allow for comparisons between groups, it does not involve experimental perturbations where the same biological system is compared before and after treatment. The "perturbation" here is the disease state itself, which is not what the query is looking for.

The query specifically asks for records that make it possible to compare pre- and post-perturbation with experimental perturbations such as drug, small RNA, CRISPR, etc. This record does not meet those criteria.

$\boxed{no}$
```

---

## Record 26

**Zenodo Link:** https://zenodo.org/api/records/3973547

**Title:** Data for "Current challenges for unseen-epitope TCR interaction prediction and a new perspective derived from image classification" (ImRex)

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to determine if it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

From the title and description, this record is about "TCR interaction prediction" and focuses on T-cell receptor (TCR) and epitope interactions. The description mentions:

- Trained model files for TCR-epitope interaction prediction
- Datasets related to TCR sequences and epitopes
- Convolutional neural networks for molecular interaction prediction
- VDJdb dataset (which is a database of T-cell receptor sequences)

Key observations:
1. This is about T-cell receptor sequence analysis, not single-cell RNA-seq
2. The data involves TCR-epitope binding prediction using machine learning models
3. The files contain trained models (.h5), evaluation metrics, and TCR sequence datasets
4. There's no mention of gene expression profiles, RNA sequencing, or perturbation experiments
5. The keywords include "T-cell receptor", "epitope", "convolutional neural network" - no RNA-seq related terms

This record is focused on computational immunology and TCR sequence analysis, which is completely different from single-cell RNA-seq gene expression profiling. It does not contain the type of data requested (scRNA-seq with pre/post perturbation comparisons).

$\boxed{no}$
```

---

## Record 27

**Zenodo Link:** https://zenodo.org/api/records/1170580

**Title:** Single-cell RNA-seq of breast cancer infiltrating T cells (case 1)

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation (or control vs perturbation) gene expression profiles.

Key observations:

1. **Data type**: This is confirmed single-cell RNA-seq data using 10X Genomics Chromium protocol
2. **Sample description**: The dataset contains CD3+ T cells FACS-sorted from breast cancer tumor samples
3. **Study design**: This appears to be a purely observational study of tumor-infiltrating T cells from breast cancer patients
4. **No perturbation mentioned**: The description only mentions isolation and sequencing of T cells from tumor samples - there's no mention of any experimental perturbation (drug treatment, CRISPR, small RNA, etc.)
5. **No control vs treatment comparison**: The data appears to be from tumor samples only, without any indication of before/after treatment or control vs perturbed conditions

The dataset is titled "Single-cell RNA-seq of breast cancer infiltrating T cells (case 1)" and the description focuses entirely on the technical aspects of cell isolation and sequencing from tumor samples. There is no indication that any experimental perturbation was applied to compare gene expression profiles before and after treatment.

This appears to be a characterization study of the natural state of tumor-infiltrating T cells rather than a perturbation experiment.

$\boxed{no}$
```

---

## Record 28

**Zenodo Link:** https://zenodo.org/api/records/14870431

**Title:** Single-cell multiomic dissection of response and resistance to chimeric antigen receptor T cells against BCMA in relapsed multiple myeloma

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Title and description**: The study focuses on "response and resistance to chimeric antigen receptor T cells against BCMA in relapsed multiple myeloma" - this clearly involves a therapeutic perturbation (CAR-T cell treatment).

2. **Study design**: The title mentions "dissection of response and resistance" which strongly suggests they compared patients/samples before and after CAR-T cell treatment, or compared responders vs non-responders.

3. **Data type**: The description mentions "Seurat objects" which are standard R objects for single-cell RNA-seq analysis, confirming this is scRNA-seq data.

4. **Files**: Contains two Seurat objects - one general dataset and one T-cell subset with TCR sequencing data added.

5. **Perturbation type**: CAR-T cell therapy is a clear therapeutic perturbation that would allow comparison of pre/post treatment states or treatment response vs resistance.

6. **Publication**: This is associated with a Nature Cancer publication, indicating high-quality peer-reviewed research.

The study design inherently requires comparing gene expression profiles before and after CAR-T cell treatment (or between responders and non-responders), which perfectly fits the criteria for comparing pre- and post-perturbation states.

$\boxed{yes}$
```

---

## Record 29

**Zenodo Link:** https://zenodo.org/api/records/1169607

**Title:** Single-cell RNA-seq of breast cancer infiltrating T cells (case 2)

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Key observations:

1. **Data type**: This is confirmed single-cell RNA-seq data using 10X Genomics technology
2. **Sample description**: The data contains CD3+ T cells isolated from breast cancer tumor samples
3. **Study design**: This appears to be a purely observational study of tumor-infiltrating T cells from cancer patients
4. **No perturbation mentioned**: The description focuses entirely on isolation and sequencing of T cells from tumor samples, with no mention of any experimental perturbations (drugs, CRISPR, small RNA, etc.)
5. **No control/treatment groups**: There's no indication of different treatment conditions or experimental manipulations
6. **Related publication**: The DOI points to a Nature Medicine paper (10.1038/s41591-018-0078-7) which would likely be about characterizing tumor-infiltrating lymphocytes rather than perturbation experiments

This dataset appears to be from a descriptive/characterization study of naturally occurring tumor-infiltrating T cells rather than an experimental perturbation study. There's no evidence of controlled perturbations or comparison groups that would allow for pre/post or control/treatment comparisons.

$\boxed{no}$
```

---

## Record 30

**Zenodo Link:** https://zenodo.org/api/records/15276655

**Title:** Single-cell RNA-seq and TCR-seq datasets for the article: Intestinal inflammation promotes gut commensal-specific CD4 T cell to initiate molecular mimicry-mediated neuroinflammation

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

Key observations:

1. **Contains scRNA-seq data**: Yes, the title and description clearly mention "Single-cell RNA-seq" datasets.

2. **Study context**: The study is about "Intestinal inflammation promotes gut commensal-specific CD4 T cell to initiate molecular mimicry-mediated neuroinflammation"

3. **Perturbation potential**: The study involves intestinal inflammation, which suggests there are likely control (non-inflamed) vs perturbed (inflamed) conditions being compared.

4. **Data completeness**: The description mentions "Processed single-cell RNA-sequencing data, reference annotations, code for preprocessing, integration, and analysis, and associated table outputs" - this suggests comprehensive data that would enable comparative analysis.

5. **Study design implications**: A study investigating how intestinal inflammation promotes specific T cell responses would almost certainly require comparing conditions before/after inflammation or control vs inflamed states.

While the description doesn't explicitly state "control vs treatment" or "pre vs post," the nature of the research (studying how inflammation promotes specific cellular responses) strongly implies comparative experimental design with different conditions that could be analyzed for differential gene expression.

The presence of processed scRNA-seq data with analysis code and the inflammatory disease context makes this very likely to contain the type of comparative data being sought.

$\boxed{yes}$
```

---

## Record 31

**Zenodo Link:** https://zenodo.org/api/records/4034929

**Title:** Combining StarDist and TrackMate example 2 -  T cell dataset

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data with pre/post perturbation comparisons.

Key observations:

1. **Data type**: The description clearly states this contains "brightfield microscopy and corresponding masks" - this is microscopy imaging data, not RNA-seq data.

2. **Technology**: The record describes using "StarDist" (a deep learning tool for cell segmentation) and "TrackMate" (cell tracking software) - these are image analysis tools, not RNA-seq analysis tools.

3. **Experimental setup**: The description mentions "Imaging was done using a 10x phase contrast objective" and "Time-lapse images were collected every 30 sec for 10 min" - this is clearly microscopy-based cell tracking, not RNA sequencing.

4. **File format**: The files are described as ".tif (16-bit for brightfield images and 8 and 16-bit for the masks)" - these are image files, not RNA-seq data files.

5. **Content**: This appears to be a training dataset for machine learning-based cell segmentation in microscopy images of T cells, not gene expression data.

This record contains microscopy imaging data for T cell tracking/segmentation, not single-cell RNA-seq data. Therefore, it does not meet the criteria for comparing pre- and post-perturbation gene expression profiles.

$\boxed{no}$
```

---

## Record 32

**Zenodo Link:** https://zenodo.org/api/records/5110753

**Title:** Immune Evasion and Epithelial-to-Mesenchymal Transition in Fallopian Tube as an Early Event for Ovarian Cancer Development in Women with Germline BRCA1 Mutation

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Let me analyze the key aspects:

**Title and Description:**
- Title: "Immune Evasion and Epithelial-to-Mesenchymal Transition in Fallopian Tube as an Early Event for Ovarian Cancer Development in Women with Germline BRCA1 Mutation"
- Description: "The single cell RNA-seq and TCR-seq data of BRCA1 mutation carriers and normal controls"

**Study Design:**
This appears to be a comparison between:
- BRCA1 mutation carriers (the "perturbation" group)
- Normal controls (the control group)

**Data Type:**
- Contains single-cell RNA-seq data (confirmed by description and GEX files)
- Also includes TCR-seq data

**Files:**
The files show clear separation between groups:
- BRCA1_1-GEX.rar, BRCA1_2-GEX.rar, BRCA1_3-GEX.rar (mutation carriers)
- Normal_1-GEX.rar, Normal_2-GEX.rar, Normal_3-GEX.rar (controls)
- Corresponding TCR files for each sample

**Perturbation Type:**
While this is not a drug, small RNA, or CRISPR perturbation, it represents a genetic perturbation (germline BRCA1 mutation) that allows comparison of gene expression profiles between perturbed (mutation carriers) and control (normal) conditions.

This dataset clearly enables comparison of gene expression profiles between a perturbation condition (BRCA1 mutation) and control condition (normal), using single-cell RNA-seq data.

$\boxed{yes}$
```

---

## Record 33

**Zenodo Link:** https://zenodo.org/api/records/7737653

**Title:** Complement activation induces excessive T cell cytotoxicity in severe COVID-19: Analysis of single cell data cohort 1 (Berlin).

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Let me analyze the key aspects:

**What this record contains:**
- Single-cell RNA-seq data from COVID-19 patients
- Analysis of T cell cytotoxicity in severe COVID-19
- Comparison between different patient groups (severe COVID-19 vs controls/convalescent)
- Raw data available at GSE175450
- Contains analysis files and processed data

**Perturbation aspect:**
The "perturbation" here is COVID-19 infection itself. The study compares:
- Severe COVID-19 patients vs healthy controls
- Different stages of COVID-19 (acute vs convalescent)
- T cell responses before and after complement activation

**Files indicate comparative analysis:**
- Multiple R markdown files for different analysis stages
- Sample metadata files
- Gene signatures for immune responses
- Clustering and annotation data
- References to comparing different patient cohorts

This represents a natural perturbation study where COVID-19 infection serves as the perturbation, and the researchers can compare gene expression profiles between:
1. Healthy controls vs COVID-19 patients
2. Different severity levels
3. Acute vs convalescent phases

The data allows for exactly the type of comparative analysis requested - examining how a perturbation (viral infection) affects single-cell gene expression profiles compared to control states.

$\boxed{yes}$
```

---

## Record 34

**Zenodo Link:** https://zenodo.org/api/records/7139735

**Title:** Data from: Clustering Deviation Index (CDI): A robust and accurate internal measure for evaluating scRNA-seq data clustering

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation or control vs perturbation gene expression profiles.

Let me analyze the key information:

**Title and Purpose**: "Clustering Deviation Index (CDI): A robust and accurate internal measure for evaluating scRNA-seq data clustering"

**Description Analysis**: 
- The study focuses on developing a metric (CDI) to evaluate clustering results in scRNA-seq data
- Contains two datasets:
  1. CT26.WT: "wild-type CT26 cells from the murine colorectal carcinoma cell line" - described as "highly homogeneous"
  2. T-CELL: "T-cells from tumor tissue of mice three weeks after 4T1 tumor injection"

**Key Issues**:
1. **No perturbation design**: The CT26.WT dataset contains only wild-type cells (homogeneous population), with no mention of any perturbation or treatment
2. **No control comparison**: The T-CELL dataset appears to be from tumor-bearing mice, but there's no indication of a control vs treatment comparison or pre/post perturbation design
3. **Primary focus**: This is a methods paper focused on clustering evaluation, not a perturbation study

**Files available**: The data files contain count matrices and cell annotations, but based on the description, these don't represent perturbation experiments.

The record describes datasets used to validate a clustering metric, not datasets designed to study the effects of perturbations (drugs, small RNA, CRISPR, etc.) on gene expression.

$\boxed{no}$
```

---

## Record 35

**Zenodo Link:** https://zenodo.org/api/records/5994318

**Title:** Signature of long-lived memory CD8+ T cells in acute SARS-CoV-2 infection

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Let me analyze the key aspects:

**Single-cell RNA-seq data**: ✓ Yes, the description clearly states this is from "single cell RNA sequencing" and includes Cell Ranger output files with cell-RNA count matrices.

**Pre- vs Post- or Control vs Perturbation comparison**: ✓ Yes, this study compares:
- Acute SARS-CoV-2 infection samples 
- Six months post-infection samples
- Healthy donor controls

The description specifically mentions sample sets comparing:
- Patients at acute timepoint vs same patients at six months post-infection
- Healthy donors as controls

**Perturbation type**: The "perturbation" here is SARS-CoV-2 infection, which is a biological perturbation that allows studying how the immune system (specifically CD8+ T cells) responds over time.

**Data completeness**: The record provides comprehensive data including:
- Filtered feature-barcode matrices
- TCR clonal analysis files
- Processed Seurat objects
- Code availability on GitHub

This dataset clearly enables comparison of gene expression profiles before and after a biological perturbation (viral infection), with proper controls, using single-cell RNA-seq technology.

$\boxed{yes}$
```

---

## Record 36

**Zenodo Link:** https://zenodo.org/api/records/6604835

**Title:** Colorectal cancer interleukin-10 blockade scRNA-seq

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Single-cell RNA-seq data**: ✓ Yes - The title mentions "scRNA-seq", keywords include "scRNAseq" and "10X Chromium", and there's an H5AD file (190528-aggr-crc.h5ad) which is a standard single-cell data format.

2. **Perturbation study**: ✓ Yes - The study involves IL-10 blockade treatment using neutralizing antibodies against IL-10 (αIL-10) in colorectal cancer liver metastases slice cultures.

3. **Control vs treatment comparison**: ✓ Yes - The description clearly indicates they tested "the anti-tumor effects of a neutralizing antibody against IL-10 (αIL-10)" which implies control vs treated conditions. The study measured effects on T cell-mediated carcinoma cell death, CD8+ T cell proportions, and macrophage polarization.

4. **Sample identification files**: The presence of "sample_identification_singlecell.csv" and "sample_identification_bulk.csv" files suggests proper sample annotation that would include treatment information.

5. **Research design**: The study design explicitly involves comparing baseline conditions to IL-10 blockade treatment effects, measuring cellular responses and gene expression changes.

This record clearly contains single-cell RNA-seq data from a perturbation experiment (IL-10 blockade) that would allow comparison of control vs treated conditions to analyze gene expression changes.

$\boxed{yes}$
```

---

## Record 37

**Zenodo Link:** https://zenodo.org/api/records/3531889

**Title:** Dataset to demonstrate  the use of NicheNet on a Seurat object

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key details from the record:

1. **Data type**: Single-cell RNA-seq dataset - ✓

2. **Perturbation comparison**: The description states this data characterizes immune cell composition "both in steady-state and 72 hours after lymphocytic choriomeningitis virus (LCMV) infection" - ✓

3. **Perturbation type**: LCMV infection is a biological perturbation that would alter gene expression profiles - ✓

4. **Data availability**: Contains Seurat objects with the processed data:
   - seuratObj.rds: full dataset
   - seuratObj_test.rds: reduced dataset with CD8 T cells and monocytes

5. **Source**: Data comes from "Medaglia et al. Spatial reconstruction of immune niches by combining photoactivatable reporters and scRNA-seq, Science 2017" - a legitimate scientific publication

6. **Comparison capability**: The dataset explicitly includes both steady-state (control) and post-infection (perturbation) conditions, making it suitable for comparing pre- and post-perturbation gene expression profiles.

This record clearly meets all the criteria: it's single-cell RNA-seq data with both control (steady-state) and perturbation (LCMV infection) conditions that would enable comparison of gene expression profiles before and after perturbation.

$\boxed{yes}$
```

---

## Record 38

**Zenodo Link:** https://zenodo.org/api/records/6232103

**Title:** SARS-CoV-2 antigen exposure history shapes phenotypes and specificity of memory CD8 T cells

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Let me analyze the key aspects:

1. **Single-cell RNA-seq data**: Yes, the description mentions "10x Genomics (5'GEX+abTCR+Feature barcoding) experiments" and "aggregated CellRanger output", which are clearly single-cell RNA-seq related.

2. **Perturbation comparison**: The study is about "SARS-CoV-2 antigen exposure history shapes phenotypes and specificity of memory CD8 T cells." This suggests the study examines how antigen exposure (perturbation) affects T cell characteristics.

3. **Pre/post or control vs perturbation design**: The title mentions "antigen exposure history shapes phenotypes" which implies comparison between different exposure states. The study appears to compare T cells with different antigen exposure histories, which would constitute a perturbation comparison.

4. **Study context**: This appears to be studying the effects of SARS-CoV-2 antigen exposure (vaccination or infection) on CD8 T cell phenotypes and specificity, which inherently involves comparing cells from different exposure conditions.

The dataset contains aggregated CellRanger output from six 10x Genomics experiments, and the biological question clearly involves comparing T cells under different antigen exposure conditions, which fits the criteria for pre/post or control vs perturbation comparisons.

$\boxed{yes}$
```

---

## Record 39

**Zenodo Link:** https://zenodo.org/api/records/14010377

**Title:** TIRTL-seq: Deep, quantitative, and affordable paired TCR repertoire sequencing

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data with pre/post or control/perturbation comparisons.

Key observations:

1. **Data Type**: This is TCR (T-cell receptor) repertoire sequencing data, not RNA-seq data. The title clearly states "TIRTL-seq: Deep, quantitative, and affordable paired TCR repertoire sequencing"

2. **Content**: The description mentions:
   - TCR clonotype data
   - TIRTL-seq protocol
   - 10x Genomics scTCR-seq (single-cell TCR sequencing, not RNA-seq)
   - 5'RACE TCR sequencing

3. **Pre/Post Comparisons**: The data does include some pre/post comparisons:
   - "aph17pre_exp_clones.tar.gz and aph17post_exp_clones.tar.gz" for pre- and post-antigen-independent T cell expansion
   - Time course data following SARS-CoV-2 infection (baseline, acute, convalescent)

4. **Single-cell aspect**: While there is single-cell data mentioned (10x scTCR-seq), it's specifically TCR sequencing, not RNA sequencing.

The fundamental issue is that this dataset is focused on TCR repertoire sequencing (immune receptor sequencing) rather than RNA-seq gene expression profiling. While it has perturbation/time course elements and single-cell components, it doesn't provide the gene expression data that would be needed for comparing pre- and post-perturbation gene expression profiles.

$\boxed{no}$
```

---

## Record 40

**Zenodo Link:** https://zenodo.org/api/records/8028614

**Title:** [Data S10] Microbiota dictate T cell clonal selection to promote graft-vs-host disease after stem cell transplantation

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

Key observations:

1. **Contains scRNA-seq data**: Yes, it has 10x Genomics sequencing data files including a feature-barcode matrix (sample_filtered_feature_bc_matrix.h5) and V(D)J annotations.

2. **Study context**: The title indicates this is about "Microbiota dictate T cell clonal selection to promote graft-vs-host disease after stem cell transplantation" - this suggests a study examining the effects of microbiota (perturbation) on T cell responses.

3. **Perturbation potential**: The study appears to examine how microbiota influence T cell clonal selection in graft-vs-host disease, which implies there are likely different microbiota conditions being compared (e.g., different microbiota compositions, or presence vs absence of certain microbes).

4. **File structure**: However, I only see one matrix file ("sample_filtered_feature_bc_matrix.h5"), which suggests this might be data from a single condition or timepoint rather than multiple conditions that would allow comparison.

5. **Missing comparison evidence**: The description doesn't explicitly mention multiple conditions, timepoints, or treatment groups. It's described as "Data S10" for "Figure 5" but doesn't specify what comparisons are being made.

While this appears to be a legitimate scRNA-seq dataset from a study that likely involves perturbations (microbiota effects), the available information doesn't clearly indicate that this specific dataset contains both control and perturbed conditions needed for comparison analysis.

$\boxed{no}$
```

---

## Record 41

**Zenodo Link:** https://zenodo.org/api/records/8381683

**Title:** Malaria drives unique regulatory responses across multiple immune cells during human infection

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Single-cell RNA-seq**: Yes, the description mentions "we performed scRNAseq of these cells" and keywords include "scRNA seq"

2. **Perturbation comparison**: Yes, this is a natural perturbation study with malaria infection as the perturbation:
   - Pre-perturbation: Day 0 (malaria infected donors before treatment)
   - Post-perturbation: Day 7 and Day 28 (after drug treatment)
   - Also includes healthy controls for additional comparison

3. **Study design**: The study collected PBMCs from 6 malaria infected donors at multiple timepoints (day 0, 7, and 28) plus 2 healthy controls

4. **Analysis approach**: The description states "Differential gene analysis between day 0 and day 28 was performed for each cell cluster and sub-cluster" - this directly indicates pre/post comparison capability

5. **Data availability**: Contains an annotated R data file (4GB) which likely contains the processed scRNA-seq data with cell annotations

This record clearly meets the criteria as it provides single-cell RNA-seq data with a perturbation (malaria infection + drug treatment) and multiple timepoints that enable pre- vs post-perturbation comparisons of gene expression profiles.

$\boxed{yes}$
```

---

## Record 42

**Zenodo Link:** https://zenodo.org/api/records/15765133

**Title:** SIGnature Attributions (T cells and NK Cells)

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- and post-perturbation comparisons.

Key observations:

1. **Purpose**: This dataset is designed for the SIGnature package, which enables "rapid querying of gene sets across many scRNA-seq datasets by leveraging precomputed gene attribution scores."

2. **Data type**: The dataset contains precomputed gene attribution scores and cell metadata, but appears to be processed data for a specific analytical tool rather than raw or processed expression data suitable for perturbation analysis.

3. **Cell types**: The dataset focuses on immune cells (T cells and NK cells) with specific annotations, but there's no mention of perturbations, treatments, controls, drugs, CRISPR, small RNA, or any experimental conditions.

4. **File contents**: The files contain:
   - Cell metadata (cell_metadata.csv.gz)
   - Attribution data (TileDB object with precomputed attributions)

5. **No perturbation context**: The description makes no reference to experimental perturbations, treatment conditions, control vs treatment comparisons, or any interventions that would allow pre/post-perturbation analysis.

This appears to be a reference dataset of immune cell types with precomputed attribution scores for use with a specific analysis package, rather than experimental data comparing different conditions or perturbation states.

$\boxed{no}$
```

---

## Record 43

**Zenodo Link:** https://zenodo.org/api/records/12606320

**Title:** Single cell T-cell Atlas (V3)

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre/post-perturbation or control vs perturbation conditions.

Let me analyze the key aspects:

**Title and Description Analysis:**
- Title: "Single cell T-cell Atlas (V3)"
- This is described as a merged dataset of 21 high-quality single-cell T-cell datasets
- Contains ~1.3M paired TCR-seq with gene expression data
- Purpose is to create a reference atlas to aid in interpreting other T-cell datasets
- Focuses on TCR-specific signatures and T-cell annotation models

**Key Issues:**
1. **Atlas/Reference Nature**: This appears to be a reference atlas created by merging multiple existing datasets, rather than an experimental dataset designed to study perturbations
2. **No Perturbation Mentioned**: The description makes no mention of any perturbations (drugs, CRISPR, small RNA, etc.) or experimental conditions
3. **Purpose**: The stated purpose is to provide a background reference for improving TCR-specific signature identification and T-cell annotation, not to study perturbation effects
4. **Methodology**: Focuses on annotation models and TCR analysis methods rather than perturbation studies

**Files:**
- Contains processed Seurat objects and label files, which are typical for reference atlases
- No indication of experimental design files or perturbation metadata

This record represents a reference atlas created for methodological purposes (improving T-cell analysis) rather than an experimental dataset designed to study perturbations and their effects on gene expression.

$\boxed{no}$
```

---

## Record 44

**Zenodo Link:** https://zenodo.org/api/records/11238538

**Title:** Reconstitution of the multiple myeloma microenvironment following lymphodepletion with BCMA CAR-T therapy

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation comparison.

Key observations:

1. **Single-cell RNA-seq data**: Yes, the record contains scRNA-seq data using 10x Genomics Chromium Single Cell 3′ v3 Libraries.

2. **Pre- vs Post-perturbation design**: Yes, this is explicitly a paired study design:
   - **Pre-perturbation**: Baseline bone marrow specimens collected on "day −4" before BCMA CAR-T therapy (P1_B, P2_B, P3_B, P4_B, P5_B, P6_B, P7_B)
   - **Post-perturbation**: Bone marrow specimens collected on "day 28" after BCMA CAR-T therapy (P1_R, P2_R, P3_R, P4_R, P5_R, P6_R, P7_R)

3. **Clear perturbation**: BCMA CAR-T therapy is the perturbation - a cellular immunotherapy treatment for multiple myeloma.

4. **Paired samples**: 7 patients (P1-P7) with paired before/after samples from each patient.

5. **Data files**: The files show .mtx format files for each sample, which are standard single-cell gene expression matrices.

6. **Study focus**: The description explicitly states this study examines "reconstitution of MM microenvironment following lymphodepletion with BCMA CAR-T therapy" and analyzes changes in the tumor microenvironment before and after treatment.

This record perfectly fits the criteria: it's single-cell RNA-seq data with a clear pre/post perturbation experimental design using CAR-T therapy as the perturbation, with paired samples from multiple patients.

$\boxed{yes}$
```

---

## Record 45

**Zenodo Link:** https://zenodo.org/api/records/6556290

**Title:** Extricating human tumour immune alterations from tissue inflammation

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

From the record data:

**What it contains:**
- Single-cell RNA-seq data (10x platform) - ✓
- Comparison between head-and-neck squamous cell carcinoma (HNSCC) tissues and inflamed oral mucosal (OM) tissues
- Focus on identifying tumor-enriched immune alterations vs general inflammation

**Key analysis:**
The study compares:
- Tumor tissues (HNSCC)
- Site-matched non-malignant, inflamed tissues (inflamed oral mucosa)

**Critical assessment:**
This is NOT a perturbation study in the sense I'm looking for. This is a comparative study between:
1. Tumor tissue (disease state)
2. Inflamed tissue (inflammatory control)

This is a tissue-type comparison study, not a perturbation experiment where the same cells/tissue are subjected to a treatment (drug, CRISPR, small RNA, etc.) and then compared before vs after treatment, or treated vs untreated controls.

The "perturbation" here is essentially the natural disease process (cancer development), not an experimental intervention that researchers applied. While scientifically valuable, this doesn't fit the criteria of having experimental perturbations like drugs, CRISPR, small RNA, etc. applied to cells/tissues.

$\boxed{no}$
```

---

## Record 46

**Zenodo Link:** https://zenodo.org/api/records/4931298

**Title:** Concurrent delivery of immune checkpoint blockade improves tumor microenvironment for vaccine-generated immunity

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

Let me analyze the key information:

**Title and Description:**
- Title: "Concurrent delivery of immune checkpoint blockade improves tumor microenvironment for vaccine-generated immunity"
- Description: "The single cell RNA-seq and TCR-seq data"
- Keywords include: scRNA-seq, T cell, cancer immunology, vaccine, immune checkpoint blockade

**File Analysis:**
The files clearly indicate different treatment conditions:
- Files with "Vac" - vaccine treatment
- Files with "aPDL1" - anti-PD-L1 (immune checkpoint blockade) treatment  
- Files with "Vac+aPDL1" - combination treatment
- Files without treatment indicators appear to be controls
- Multiple timepoints (D10, D20) and tissue types (LN=lymph node, TM=tumor, SP=spleen)

**Evidence of Perturbation Comparisons:**
The file naming clearly shows this is a controlled experiment comparing:
1. Control conditions (no treatment)
2. Vaccine alone (Vac)
3. Anti-PD-L1 alone (aPDL1) 
4. Combination treatment (Vac+aPDL1)

This setup allows for multiple types of comparisons:
- Control vs each treatment
- Single treatments vs combination
- Pre vs post treatment (different timepoints)

**Data Type:**
- Confirmed single-cell RNA-seq (scRNA-seq in keywords, GEX files)
- Also includes TCR-seq data

This record clearly contains single-cell RNA-seq data from a well-designed experiment with multiple perturbation conditions (vaccine and/or immune checkpoint blockade) that can be compared against controls and each other.

$\boxed{yes}$
```

---

## Record 47

**Zenodo Link:** https://zenodo.org/api/records/16948925

**Title:** Blood and tissue correlates of steroid non-response in checkpoint inhibition-induced immune-related adverse events

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Contains scRNA-seq data**: Yes, the record includes "integrated_scRNAseq_data.rds" containing CD3+ T cell scRNA-seq data from three published datasets.

2. **Pre/post comparison capability**: Yes, the description clearly states the spectral flow data was "generated in patients with irAEs before and after treatment with corticosteroids." This indicates a clear pre- and post-perturbation design.

3. **Perturbation type**: The perturbation is corticosteroid treatment, which qualifies as a drug perturbation.

4. **Study context**: The study examines immune-related adverse events from checkpoint inhibitors and responses to steroid treatment, providing a clinical perturbation model.

5. **Data accessibility**: The files are openly available and include both the processed scRNA-seq data and related flow cytometry results.

While the record mentions that the scRNA-seq data comes from reanalyzed published datasets (GSE206301, GSE189040, GSE144469), the description indicates these were integrated and reanalyzed specifically for studying steroid treatment responses in the context of checkpoint inhibitor-induced adverse events. The presence of before/after treatment data makes this suitable for pre/post perturbation comparisons.

$\boxed{yes}$
```

---

## Record 48

**Zenodo Link:** https://zenodo.org/api/records/15271929

**Title:** Activation-Induced Marker (AIM) Sequencing of Healthy Human T Cells

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Single-cell RNA-seq**: Yes, this is clearly single-cell data - it mentions "CITE-sequencing" (which includes scRNA-seq) and contains 42,370 cells total.

2. **Perturbation present**: Yes, there is a clear perturbation - T cells were stimulated with a peptide pool (CEFX) and anti-CD28/CD49d co-stimulation.

3. **Control vs perturbation comparison possible**: Yes, the description explicitly states cells were sorted into:
   - AIM-positive (activated/stimulated): 12,743 cells
   - AIM-negative (unactivated): 15,369 cells  
   - Mock (control): 14,258 cells

4. **Data format**: The file is provided as an h5ad file (810MB), which is a standard format for single-cell data that typically contains both count matrices and metadata.

5. **Methodology**: The study uses Activation-Induced Marker (AIM) sequencing to identify and sort cells based on activation status, allowing direct comparison between stimulated and unstimulated T cells from the same donors.

This dataset clearly enables comparison of gene expression profiles between control (mock/AIM-negative) and perturbed (peptide-stimulated/AIM-positive) conditions in T cells, which fits exactly what you're looking for.

$\boxed{yes}$
```

---

## Record 49

**Zenodo Link:** https://zenodo.org/api/records/7031491

**Title:** Single-cell transcriptome analysis of the in vivo response to viral infection in the cave nectar bat Eonycteris spelaea

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Key observations:

1. **Single-cell RNA-seq**: ✓ Yes, the title and description clearly indicate this is "single-cell transcriptome sequencing (scRNA-seq)"

2. **Perturbation study**: ✓ Yes, this is a viral infection study comparing responses "upon in vivo infection with a double-stranded RNA virus, Pteropine orthoreovirus PRV3M"

3. **Pre/post or control vs treatment comparison**: ✓ Yes, the description mentions analyzing "transcriptional responses in the bat lungs upon in vivo infection" and discusses changes "after viral infection," indicating there are both infected and control/baseline conditions

4. **Actual data availability**: ✗ **Critical issue** - The files section only contains "Eonycteris_spelaea_transcriptome.fasta" (372MB), which is just a reference transcriptome file used for alignment, not the actual scRNA-seq expression data.

The description even explicitly states: "This upload is the transcriptome fasta file used for alignment for the dataset."

While this study clearly fits the criteria conceptually (scRNA-seq with viral perturbation allowing pre/post comparison), this particular Zenodo record only contains the reference transcriptome, not the actual single-cell expression data that would be needed for the comparative analysis.

$\boxed{no}$
```

---

## Record 50

**Zenodo Link:** https://zenodo.org/api/records/7997382

**Title:** IL-18 couples innate and adaptive immune cell activation in acute multisystem inflammatory syndrome in children (MIS-C)

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- and post-perturbation comparisons.

Key observations:

1. **Contains scRNA-seq data**: The description explicitly mentions "scRNA-Seq data" and the files include filtered feature barcode matrices (.h5 files) which are standard 10x Genomics single-cell RNA-seq outputs.

2. **Has paired timepoints**: The description clearly states "we have 10 PBMC samples, from 5 MIS-C children at paired time points. T1 stands for admission time and T3 follow-up time, about 1 month post hospital discharge."

3. **Pre/post comparison possible**: The study design involves comparing samples from the same patients at two different time points:
   - T1: Admission time (acute phase of MIS-C)
   - T3: Follow-up time (~1 month post discharge, recovery phase)

4. **File structure supports this**: The files show paired samples for each patient ID (1046, 1061, 1066, 1076, 1084) with both T1 and T3 timepoints, including both gene expression matrices and TCR/BCR sequencing data.

5. **Perturbation context**: While this isn't an experimental perturbation like drug treatment or CRISPR, MIS-C represents a disease state perturbation, and the comparison between acute disease (T1) and recovery (T3) represents a biological perturbation-response system that allows for meaningful pre/post comparison of gene expression profiles.

The dataset clearly enables comparison of gene expression profiles before and after the disease perturbation (acute MIS-C vs recovery), with proper paired sample design from the same individuals.

$\boxed{yes}$
```

---

## Record 51

**Zenodo Link:** https://zenodo.org/api/records/13341562

**Title:** Ex vivo modeling of  precision immuno-oncology responses in lung cancer

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Let me analyze the key aspects:

1. **Single-cell RNA-seq**: ✓ Yes, explicitly mentioned as "Single-cell RNA-sequencing (scRNA-seq) data"

2. **Pre/post or control vs perturbation comparison**: ✓ Yes, the experimental design clearly shows:
   - Control conditions: "Tumor cells alone" 
   - Perturbation conditions: "Tumor cells and ts-immune cells + Nivolumab" (drug treatment)
   - The perturbation is Nivolumab (an immunotherapy drug)

3. **Data availability**: ✓ Yes, provides:
   - Processed RNA-seq data (feature_bc_matrices.zip)
   - Seurat objects for analysis
   - Clear sample descriptions with experimental conditions

4. **Experimental design**: The table shows a clear comparison structure across 3 donors (Lung-19, Lung-35, Lung-25) with:
   - Tumor cells alone (control)
   - Tumor cells + immune cells (intermediate condition)
   - Tumor cells + immune cells + Nivolumab (drug perturbation)

This dataset perfectly fits the criteria as it provides single-cell RNA-seq data with clear control vs drug perturbation (Nivolumab) comparisons, allowing analysis of how the drug treatment affects gene expression profiles in the tumor-immune cell co-culture system.

$\boxed{yes}$
```

---

## Record 52

**Zenodo Link:** https://zenodo.org/api/records/3709402

**Title:** Dataset related to article "Neutrophils Driving Unconventional T Cells Mediate Resistance against Murine Sarcomas and Selected Human Tumors"

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

Key observations:

1. **Single-cell RNA-seq confirmed**: The description explicitly mentions "Bulk and single-cell RNA sequencing (scRNA-seq) analyses unveiled the innate-like features and diversity of UTCαβ associated with neutrophil-dependent anti-sarcoma immunity."

2. **Perturbation context**: This study involves a genetic approach and examines immune responses in the context of 3-methylcholantrene-induced carcinogenesis. The research involves neutrophil depletion/manipulation and adoptive transfer experiments, which constitute perturbations.

3. **Comparative design**: The study examines "neutrophil-dependent" vs presumably neutrophil-independent conditions, and involves "resistance against primary 3-methylcholantrene-induced carcinogenesis," suggesting control vs treatment comparisons.

4. **Files available**: The record contains multiple Excel files with data, including files labeled for specific figures that likely contain the comparative data.

5. **Research focus**: The study investigates how neutrophils drive unconventional T cell responses, which inherently involves comparing conditions with and without neutrophil-mediated effects.

The record clearly contains single-cell RNA-seq data from a study designed to compare different experimental conditions (neutrophil-dependent vs independent immunity, carcinogen-induced vs control conditions), which fits the criteria for pre/post or control vs perturbation comparisons.

$\boxed{yes}$
```

---

## Record 53

**Zenodo Link:** https://zenodo.org/api/records/11043793

**Title:** Transcription start site analysis for heterogenous CD4+ T cells using 5′ scRNA-seq

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Data type**: This is indeed single-cell RNA-seq data (5' scRNA-seq) on human CD4+ T cells
2. **Purpose**: The record focuses on "Transcription start site analysis for heterogenous CD4+ T cells" using a method called ReapTEC
3. **Content**: The description mentions profiling gene expression and enhancer activity, but there's no mention of any perturbations, treatments, controls, drugs, CRISPR, small RNA, or any experimental conditions being compared
4. **Files**: The files include CTSS (Cap Trapping Site Sequencing) files, Seurat objects, and annotation files, but nothing in the file names suggests treatment/control comparisons
5. **Study design**: This appears to be a methods/technique paper demonstrating the ReapTEC pipeline on heterogeneous CD4+ T cells, not a perturbation study

The record does not mention any perturbations (drug treatments, CRISPR modifications, small RNA interventions, etc.) or any experimental design involving pre/post or control/treatment comparisons. It appears to be focused on demonstrating a computational method (ReapTEC) for analyzing transcription start sites in heterogeneous cell populations, rather than studying the effects of perturbations.

$\boxed{no}$
```

---

## Record 54

**Zenodo Link:** https://zenodo.org/api/records/7751831

**Title:** Single-cell RNA-seq count data used in differential expression benchmark study

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- and post-perturbation comparisons.

Let me analyze the key details:

**Title**: "Single-cell RNA-seq count data used in differential expression benchmark study"

**Description analysis**:
- Contains count matrices and metadata from "simulated and real world immune cell single-cell RNA-seq experiments"
- Includes 10k Human PBMCs data (real data, but no mention of perturbations)
- Contains BLUEPRINT bulk RNA-seq data (not single-cell)
- Contains simulated data files (sim_data*)

**Files analysis**:
- `10k_*`: Filtered 10x Genomics PBMC data - this is typically unperturbed control data
- `blueprint_*`: Bulk RNA-seq data and differential expression results
- `sim_data_*`: Multiple simulated datasets with different cell numbers (20 vs 20, 200 vs 200, etc.)

**Key issues**:
1. The real single-cell data appears to be standard 10x PBMC data, which typically doesn't include perturbations
2. The "vs" notation in simulated data files (e.g., "20_vs_20", "200_vs_200") suggests comparison groups, but this is likely referring to sample sizes for benchmarking differential expression methods, not perturbation vs control comparisons
3. The description emphasizes this is for "differential expression benchmark study" - meaning it's designed to test DE methods, not necessarily to study biological perturbations
4. No explicit mention of any perturbations (drugs, CRISPR, small RNA, etc.)

While this dataset contains single-cell RNA-seq data and appears to have comparison groups, it seems to be primarily a methodological benchmarking dataset rather than a biological perturbation study. The comparisons are likely between different cell types or simulated conditions for testing statistical methods, not actual perturbation experiments.

$\boxed{no}$
```

---

## Record 55

**Zenodo Link:** https://zenodo.org/api/records/15125168

**Title:** TCRseq of MCMV M38+ CD8+ T cells isolated from brain and blood of 9 month old 3xTG and C57Bl/6 mice (6 month infection)

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

Key observations:

1. **Data Type**: The title and description clearly indicate this is "TCRseq" (T-cell receptor sequencing), not RNA-seq. TCR sequencing analyzes T-cell receptor sequences, which is fundamentally different from gene expression profiling via RNA-seq.

2. **Bulk vs Single-cell**: The description explicitly states "Bulk TCRseq", not single-cell sequencing.

3. **Study Design**: While there is a comparison between two mouse strains (3xTG and C57Bl/6) and two tissue types (brain and blood), this appears to be comparing different genotypes/conditions rather than a perturbation study with clear pre/post or control vs treatment design.

4. **Files**: The CSV files appear to contain TCR peptide data based on the naming convention, not gene expression data.

This record fails to meet the criteria on multiple fronts:
- It's TCR sequencing, not RNA sequencing
- It's bulk sequencing, not single-cell
- It doesn't appear to be a perturbation study in the sense requested

$\boxed{no}$
```

---

## Record 56

**Zenodo Link:** https://zenodo.org/api/records/10894666

**Title:** Understanding the pathophysiological mechanism of Mulvihill-Smith syndrome global patient-13 using sc-MULTI-omics approach: a case report

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

Key observations:

1. **Single-cell RNA-seq**: Yes, the description clearly mentions "single-cell RNA sequencing (sc-RNA-seq)" and "sc-MULTI-omics RNA-seq"

2. **Comparison aspect**: The study compares blood samples from an MSS patient with their mother as a control. The description states "We further showed that central memory CD4+ T cells and effector memory CD8+ T cells were enriched compared with mother."

3. **Nature of comparison**: This appears to be a disease vs control comparison rather than a pre/post perturbation study. The MSS patient has a genetic syndrome (Mulvihill-Smith syndrome) compared to the healthy mother.

4. **Perturbation type**: While this isn't a controlled experimental perturbation (drug, small RNA, CRISPR), it does represent a biological perturbation in the form of a genetic disorder affecting cellular function.

5. **Data availability**: There's a single R data file (obj.Rds) that likely contains the processed single-cell data.

The record contains single-cell RNA-seq data with a comparison design (patient vs mother/control), which fits the criteria of comparing perturbed vs unperturbed states, even though the perturbation is a genetic syndrome rather than an experimental intervention.

$\boxed{yes}$
```

---

## Record 57

**Zenodo Link:** https://zenodo.org/api/records/14872876

**Title:** Hallmarks of T-cell exhaustion and antigen experience are absent in multiple myeloma from diagnosis to maintenance therapy

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Key observations:

1. **Contains scRNA-seq data**: Yes - there's processed CD8 T cell scRNA-seq data (`adata-rev.h5ad`) and analysis code (`scRNA-seq_code.tar`)

2. **Study context**: This is a study of T-cell exhaustion in multiple myeloma patients "from diagnosis to maintenance therapy" - suggesting longitudinal sampling

3. **Perturbation aspect**: The title mentions comparing states "from diagnosis to maintenance therapy," which implies comparing T cells before and after treatment (therapy as perturbation)

4. **Data structure**: The description mentions "all patients and samples combined" in the processed data file, suggesting multiple time points/conditions per patient

5. **Study design**: The longitudinal nature (diagnosis → maintenance therapy) inherently provides a treatment perturbation comparison

This appears to be a clinical study tracking T-cell states before and after multiple myeloma treatment, where the therapeutic intervention serves as the perturbation. The scRNA-seq data would allow comparison of CD8 T cell gene expression profiles pre-treatment (at diagnosis) vs post-treatment (during maintenance therapy).

While this isn't an experimental perturbation like drug treatment in cell culture or CRISPR knockout, it does provide the requested comparison framework with clinical treatment as the perturbation.

$\boxed{yes}$
```

---

## Record 58

**Zenodo Link:** https://zenodo.org/api/records/14661972

**Title:** Microscopic Colitis single-cell RNAseq

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

From the description, this study involves:
- Patients with microscopic colitis 
- Patients with chronic diarrhea without histologic signs of microscopic colitis
- Unaffected controls
- Single-cell RNA sequencing using 10X genomics and inDrops technologies

This appears to be a case-control study comparing different patient populations (microscopic colitis patients vs controls vs patients with chronic diarrhea), rather than a perturbation study where the same samples/cells are compared before and after treatment with drugs, small RNA, CRISPR, etc.

The study design is comparing different disease states/patient groups rather than examining the effects of experimental perturbations on cells. There's no mention of any interventional treatments, drug applications, genetic manipulations, or other perturbations that would create a before/after comparison scenario.

While this is single-cell RNA-seq data that involves comparisons between groups, it doesn't fit the criteria of pre- vs post-perturbation or control vs perturbation studies as specified in the query.

$\boxed{no}$
```

---

## Record 59

**Zenodo Link:** https://zenodo.org/api/records/15252874

**Title:** Integrative spatial omics reveals distinct tumor-promoting multicellular niches and immunosuppressive mechanisms in African American and European American patients with TNBC (Spatial Transcriptomic 10X Visium portion)

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to determine if it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Data type**: This is **spatial transcriptomics** data (10X Visium), not single-cell RNA-seq. The title explicitly mentions "Spatial Transcriptomic 10X Visium portion" and the description refers to "spatial transcriptomics" and "spot-separated gene expression data."

2. **Study design**: This is a comparative study between African American (AA) and European American (EA) patients with triple-negative breast cancer (TNBC). It compares different patient populations, not perturbation vs control conditions.

3. **No perturbation mentioned**: The description does not mention any experimental perturbations (drugs, small RNA, CRISPR, etc.). Instead, it focuses on characterizing tumor microenvironments between racial groups.

4. **Study focus**: The research examines spatial organization of tumor microenvironments and immune responses, comparing naturally occurring biological differences between patient populations rather than experimental interventions.

This record fails to meet the criteria on two key points:
- It's spatial transcriptomics, not single-cell RNA-seq
- It's a population comparison study, not a perturbation experiment

$\boxed{no}$
```

---

## Record 60

**Zenodo Link:** https://zenodo.org/api/records/15314431

**Title:** Differential memory enrichment of cytotoxic CD4 T cells in Parkinson's disease patients reactive to ⍺-synuclein – Source data

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation (or control vs perturbation) gene expression profiles.

Let me analyze the key aspects:

1. **Single-cell RNA-seq data**: The description mentions "scRNAseq data" in the second tab of the Excel file, so this criterion is met.

2. **Perturbation comparison**: The study is about "cytotoxic CD4 T cells in Parkinson's disease patients reactive to α-synuclein." This appears to be comparing:
   - Parkinson's disease patients vs controls (disease vs healthy)
   - T cells reactive to α-synuclein vs non-reactive cells

3. **Data content**: The description indicates the file contains:
   - Flow cytometry data (first tab)
   - scRNAseq data with "cluster frequency of all samples" (second tab)

4. **Study design**: This appears to be studying the immune response in Parkinson's disease, specifically looking at T cell reactivity to α-synuclein protein, which would involve comparing different cell populations or conditions.

The record contains single-cell RNA-seq data and appears to involve comparisons between different conditions (Parkinson's patients vs controls, and reactive vs non-reactive T cells). While it's not a traditional experimental perturbation like drug treatment or CRISPR, it does involve comparing gene expression profiles between different states/conditions, which fits the broader criteria of comparing control vs perturbation scenarios.

$\boxed{yes}$
```

---

## Record 61

**Zenodo Link:** https://zenodo.org/api/records/5899714

**Title:** Single Cell Phenotypic Profiling to Identify a Set of Immune Cell Protein Biomarkers for Relapsed and Refractory Diffuse Large B Cell Lymphoma: A Single-Center Study

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre/post or control vs perturbation comparisons.

Let me analyze the key aspects:

1. **Data type**: The record mentions both single-cell RNA sequencing (scRNA-seq) and mass cytometry (CyTOF). However, the actual uploaded dataset appears to be only CyTOF data based on the file name "20220125_Cytof_fcsrawdata.rar".

2. **Study design**: This is a case-control study comparing:
   - 18 PBMC specimens from patients with relapsed/refractory (R/R) DLBCL
   - 5 PBMC specimens from healthy volunteers as controls

3. **Perturbation aspect**: This study compares disease state (R/R DLBCL) vs healthy controls, but this is not a perturbation study in the sense of drug treatment, CRISPR, small RNA, etc. The "perturbation" here is the disease state itself, not an experimental intervention.

4. **Available data**: The description states that scRNA-seq was performed on 8 R/R DLBCL samples, but only the CyTOF validation data appears to be uploaded. The actual scRNA-seq data doesn't seem to be included in this record.

5. **Comparison capability**: While there is a control vs case comparison possible, the uploaded data appears to be CyTOF (protein-level) rather than RNA-seq data.

Since the query specifically asks for single-cell RNA-seq data and this record appears to only contain CyTOF data (despite mentioning scRNA-seq in the methods), and since this is not a perturbation study in the experimental sense requested, this record should not be shortlisted.

$\boxed{no}$
```

---

## Record 62

**Zenodo Link:** https://zenodo.org/api/records/8063560

**Title:** Comparative Analysis of Droplet- vs. Microwell-based Whole Transcriptome  Single-Cell Sequencing Technologies in Complex Human Tissues

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Let me analyze the key aspects:

**Title and Description Analysis:**
- The title focuses on "Comparative Analysis of Droplet- vs. Microwell-based Whole Transcriptome Single-Cell Sequencing Technologies"
- The description explains this is a methodological comparison between two scRNA-seq platforms (10X Chromium vs. BD Rhapsody)
- The study uses samples from prostate cancer patients undergoing radical prostatectomy
- The focus is on comparing technical platforms, not biological perturbations

**Study Design:**
- This appears to be a platform comparison study using the same tissue samples
- The "comparison" here is between two different sequencing technologies, not between control vs. treated conditions
- No mention of any perturbations (drugs, small RNA, CRISPR, etc.)
- No indication of before/after treatment comparisons

**Data Content:**
- Contains one file: "Prostate_RAW.h5ad" (raw single-cell data)
- The data appears to be from prostate cancer tissue samples
- No indication of multiple time points or treatment conditions

**Perturbation Criteria:**
The record does not mention any:
- Drug treatments
- Small RNA interventions
- CRISPR modifications
- Any other experimental perturbations
- Pre/post treatment comparisons

This is purely a technical/methodological study comparing sequencing platforms using clinical samples, not an experimental perturbation study.

$\boxed{no}$
```

---

## Record 63

**Zenodo Link:** https://zenodo.org/api/records/8417887

**Title:** Spatiotemporal Profiling Unveiling the Cellular Organization Patterns and Local Protumoral Immune Microenvironment Remodeling in Early Lung Adenocarcinoma Progression

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Let me analyze the key aspects:

**What this dataset contains:**
- Single-cell RNA-seq data from lung adenocarcinoma samples
- Data from 8 patients at different pathological stages
- Spatial transcriptomics combined with scRNA-seq
- Focus on tumor microenvironment and cellular organization patterns

**What I'm looking for:**
- Pre- vs post-perturbation comparisons
- Control vs perturbation comparisons
- Any perturbations like drugs, small RNA, CRISPR, etc.

**Analysis of this record:**
The description and methodology clearly indicate this is a **natural disease progression study** comparing different pathological stages of lung adenocarcinoma. The study examines:
- "samples from 8 patients with lung adenocarcinoma at different pathological stages"
- "local microenvironment characteristics that underlie LUAD progression"
- Natural tumor progression from early to invasive stages

This is **NOT** a perturbation study. There are no mentions of:
- Drug treatments
- CRISPR interventions
- Small RNA perturbations
- Any experimental perturbations
- Control vs treated comparisons

Instead, this compares different natural disease states/stages, which does not meet the criteria for perturbation studies where researchers actively intervene with treatments or modifications.

$\boxed{no}$
```

---

## Record 64

**Zenodo Link:** https://zenodo.org/api/records/13756270

**Title:** Development of compact transcriptional effectors using high-throughput measurements in diverse contexts

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

From the record data:

**Title**: "Development of compact transcriptional effectors using high-throughput measurements in diverse contexts"

**Description**: The study describes "dCas9-mediated high-throughput recruitment (HT-recruit), a pooled screening method for quantifying effector function at endogenous target genes" and tests effector function across varied contexts. It mentions CRISPR-based perturbations (CRISPRi, CRISPRa) for manipulating transcription.

**Key observations**:
1. **Perturbation type**: Yes - involves CRISPR-based perturbations (dCas9-mediated recruitment, CRISPRi, CRISPRa)
2. **High-throughput measurement**: Yes - mentions "high-throughput measurements" and "pooled screening"
3. **Gene expression quantification**: Yes - quantifies effector function at target genes
4. **Files**: Contains two Excel files with "Pfam library data" and "Tiling library data" - these appear to be processed datasets

**Critical assessment**:
- The study clearly involves perturbations (CRISPR-based transcriptional effectors)
- It measures gene expression changes in response to these perturbations
- The methodology (HT-recruit) is designed to quantify transcriptional effects
- The data files suggest processed results from library screens

However, I notice the description doesn't explicitly mention "single-cell RNA-seq" - it refers to "high-throughput measurements" which could potentially be bulk RNA-seq or other methods. But given that this is a pooled screening approach testing thousands of effectors, and the scale of the libraries mentioned (5,092 and 114,288 sequences), single-cell RNA-seq would be the most likely technology to enable such high-throughput, multiplexed measurements.

The record clearly provides pre/post-perturbation comparison data for transcriptional effectors, which matches the criteria.

$\boxed{yes}$
```

---

## Record 65

**Zenodo Link:** https://zenodo.org/api/records/10029318

**Title:** CD45+ cells from human bladder cancer specimens

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation (or control vs perturbation) gene expression profiles.

Let me analyze the key aspects:

**What this record contains:**
- Single-cell RNA-seq data from human bladder cancer specimens
- CD45+ cells from both blood (B samples) and tumor (T samples) from patients
- The study compares NK cells from blood vs. tumor microenvironment
- Files include expression matrices and metadata for samples B3, B4, B5, T3, T4, T5

**Perturbation aspect:**
The study investigates how the tumor microenvironment affects NK cells, particularly:
- TGF-β signaling effects on NK cells
- CD16 downregulation in tumor-infiltrating NK cells
- Transition to ILC1-like NK cells in the tumor environment

**Key consideration:**
While this dataset compares cells from different anatomical locations (blood vs tumor), this represents cells exposed to different microenvironments rather than a controlled perturbation experiment. The "perturbation" here is the natural tumor microenvironment's effect on infiltrating immune cells, but it's not a controlled experimental perturbation like drug treatment, CRISPR, or small RNA intervention applied to the same cells/samples.

The comparison is between:
- Blood NK cells (control/baseline state)
- Tumor-infiltrating NK cells (naturally perturbed by tumor microenvironment)

This is more of a comparative study of cells in different physiological contexts rather than a controlled perturbation experiment, though it does reveal perturbation-like effects of the tumor microenvironment.

Given that the criteria allow for any perturbation and this does show the effects of environmental perturbation on gene expression profiles with clear before/after comparison potential, this could be valuable for perturbation analysis studies.

$\boxed{yes}$
```

---

## Record 66

**Zenodo Link:** https://zenodo.org/api/records/11658091

**Title:** scTransformers - Dataset : Cross Tissue Immune Cells

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation comparisons.

Let me analyze the key aspects:

**Title and Purpose**: "scTransformers - Dataset : Cross Tissue Immune Cells"

**Description Analysis**: 
- This is focused on cell type annotation using AI tools (scBERT and scGPT)
- The dataset is described as: "Cell atlas across tissue in human immune system: Immune compartment of 15 tissues from six deceased adult donors. It contains 329,762 cells, 36,398 genes and 35 different cell types."
- The study appears to be about testing and comparing cell annotation methods

**Key Issues**:
1. **No mention of perturbations**: There is no indication of any drug treatments, CRISPR interventions, small RNA knockdowns, or any other experimental perturbations
2. **Cross-tissue comparison, not perturbation comparison**: This appears to be a reference atlas comparing immune cells across different tissues from donors, not comparing pre/post treatment conditions
3. **Methodological focus**: The primary purpose is to evaluate cell annotation algorithms, not to study perturbation effects
4. **Static reference data**: This seems to be a reference atlas rather than an experimental dataset with treatment conditions

The dataset contains single-cell RNA-seq data, but it does not provide the pre- vs post-perturbation comparison capability that is specifically requested. It's a cross-tissue immune cell atlas designed for annotation tool evaluation, not a perturbation study.

$\boxed{no}$
```

---

## Record 67

**Zenodo Link:** https://zenodo.org/api/records/11658106

**Title:** scTransformers - Dataset : Cross Tissue Immune Cells

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to determine if it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Let me analyze the key aspects:

1. **Data type**: This is clearly single-cell RNA-seq data - it contains "255,901 cells, 32,922 genes and 33 different cell types" from human thymic development.

2. **Study design**: The description indicates this is a "Cell atlas of human thymic development" covering:
   - 15 embryonic and fetal thymuses (7-17 post-conceptional weeks)
   - 9 postnatal thymuses (pediatric and adult samples)

3. **Purpose**: The dataset is focused on testing cell annotation tools (scBERT and scGPT) for single-cell RNA-seq data analysis.

4. **Perturbation aspect**: This appears to be a developmental atlas study comparing different developmental stages and ages, but there's no mention of any experimental perturbations like:
   - Drug treatments
   - Small RNA interventions
   - CRISPR modifications
   - Any other experimental manipulations

The data represents natural developmental progression rather than controlled experimental perturbations. While it does allow comparisons between different developmental stages/time points, it doesn't involve the type of experimental perturbations (drugs, CRISPR, small RNA, etc.) that the query specifically asks for.

The study is primarily methodological, focused on validating cell annotation algorithms rather than studying perturbation effects.

$\boxed{no}$
```

---

## Record 68

**Zenodo Link:** https://zenodo.org/api/records/16603175

**Title:** ScRNAseq analysis of data from patients with T1D and healthy donors

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Let me analyze the key details:

**Title and Description:**
- "ScRNAseq analysis of data from patients with T1D and healthy donors"
- The study compares T-cell states between patients with Type 1 Diabetes (T1D) and healthy donors
- Focus is on "An imbalance of stem-like and effector T-cell states in early type 1 diabetes"

**Data Type:**
- Clearly single-cell RNA-seq (scRNAseq) data
- Contains PBMC samples
- Has both initial and processed .rds files from 10x sequencing

**Comparison Design:**
This appears to be a **disease vs healthy control** comparison, not a perturbation experiment. The "perturbation" here would be the disease state (T1D) compared to healthy controls, but this is fundamentally different from what you're looking for.

**What you're seeking:**
- Pre- vs post-perturbation comparisons
- Control vs perturbation with interventions like drugs, small RNA, CRISPR, etc.
- This implies experimental manipulation/treatment of cells

**What this record provides:**
- Disease state vs healthy state comparison
- No experimental perturbation/intervention
- No pre/post treatment timepoints
- This is an observational study of disease-associated changes, not an experimental perturbation study

While this is valuable scRNA-seq data with a comparison design, it doesn't meet your specific criteria for perturbation experiments where cells/samples are experimentally manipulated and compared before/after or control/treatment.

$\boxed{no}$
```

---

## Record 69

**Zenodo Link:** https://zenodo.org/api/records/8240488

**Title:** COVID-19 vaccination single cell datasets

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation comparison.

Key observations:

1. **Contains single-cell RNA-seq data**: Yes, the record includes multiple single-cell datasets (CITE-seq, ASAP-seq, ECCITE-seq) with RNA modalities.

2. **Has perturbation**: Yes, COVID-19 vaccination serves as the perturbation/intervention.

3. **Has pre- and post-perturbation timepoints**: Yes, the description clearly states samples were collected at:
   - Pre-vaccination (Day 0) 
   - Post-primary vaccination (Day 2 and Day 10)
   - Seven days post-boost vaccination (Day 28)

4. **Allows comparison**: Yes, the temporal design with baseline and multiple post-vaccination timepoints enables comparison of gene expression profiles before and after the vaccination perturbation.

5. **Data completeness**: The record includes processed Seurat objects, count matrices, and additional analysis files that would facilitate such comparisons.

This dataset clearly fits the criteria as it provides single-cell RNA-seq data with a well-defined perturbation (vaccination) and multiple timepoints that allow for robust pre- vs post-perturbation gene expression analysis.

$\boxed{yes}$
```

---

## Record 70

**Zenodo Link:** https://zenodo.org/api/records/15656860

**Title:** Single-cell transcriptomic and proteomic analysis of Parkinson's disease brains

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation or control vs perturbation gene expression profiles.

Let me analyze the key aspects:

1. **Single-cell RNA-seq data**: ✓ Yes, this is clearly single-nucleus RNA-seq (snRNA-seq) data from ~80,000 nuclei using 10x Genomics platform.

2. **Comparison design**: This study compares:
   - 6 individuals with late-stage Parkinson's disease (PD) 
   - 6 age-matched controls
   - Analysis of prefrontal cortex from postmortem human brains

3. **Type of perturbation**: This is a disease vs control comparison, where Parkinson's disease represents the "perturbation" compared to healthy controls.

4. **Data availability**: The description mentions the data is available via the ASAP CRN Cloud platform, though the actual raw data files are not directly in this Zenodo deposit (only a README PDF is listed in the files).

This fits the criteria because:
- It's single-cell RNA-seq data
- It has a clear comparison design (PD patients vs healthy controls)
- Disease state can be considered a form of biological perturbation
- The study identified differential gene expression between conditions
- It allows comparison of gene expression profiles between the two conditions

While this is a disease/control comparison rather than an experimental perturbation (like drug treatment, CRISPR, etc.), disease vs control studies are commonly used to understand perturbation effects and the user specified "any perturbation."

$\boxed{yes}$
```

---

## Record 71

**Zenodo Link:** https://zenodo.org/api/records/16285216

**Title:** Simulated multi-condition scRNA-seq data

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it meets the criteria for single-cell RNA-seq data that allows comparison of pre- and post-perturbation (or control vs perturbation) gene expression profiles.

Key observations:

1. **Single-cell RNA-seq**: ✓ The title and description clearly indicate this is "single-cell RNA sequencing data"

2. **Control vs perturbation design**: ✓ The description explicitly states:
   - "three experimental conditions"
   - "The control group maintains natural cellular variations without perturbation effects"
   - "two treatment groups introduce cell-type-specific condition effects"
   - Treatment 1: "1.5-fold effect exclusively on CD4+ naive T cells"
   - Treatment 2: "2-fold effect exclusively on B cells"

3. **Comparative analysis capability**: ✓ The data is specifically designed "to benchmark scCausalVI and other computational methods for analyzing perturbational single-cell experiments" and "enables systematic evaluation of methods that aim to disentangle inherent cellular heterogeneity from treatment-induced changes"

4. **Data format**: ✓ The file is provided as "simulated_balanced_data.h5ad" which is a standard single-cell analysis format

5. **Metadata**: ✓ Includes "accompanying metadata specifying cell type labels and experimental condition assignments"

This record clearly contains simulated scRNA-seq data with a control condition and two treatment conditions, specifically designed for benchmarking perturbation analysis methods. It perfectly fits the criteria for comparing control vs perturbation gene expression profiles.

$\boxed{yes}$
```

---

## Record 72

**Zenodo Link:** https://zenodo.org/api/records/14234956

**Title:** processed scRNA-seq data for Neuwirth & Malzl et al. 2024

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation or control vs perturbation gene expression profiles.

From the description, this dataset contains scRNA-seq data from various inflammatory diseases:
- Psoriasis and Sarcoidosis PBMC data (patient blood vs healthy controls)
- Atopic dermatitis skin data (healthy vs atopic dermatitis patient skin)
- Psoriasis and Sarcoidosis skin data (patient skin vs healthy controls)
- IBD colon data (Crohn's disease and ulcerative colitis patients vs healthy controls)

The key observation is that this study compares **disease states vs healthy controls** across multiple inflammatory conditions. While these are not experimental perturbations (like drug treatments, CRISPR, or small RNA interventions), they represent biological perturbations where the disease condition can be considered the "perturbation" and healthy controls represent the baseline state.

The data includes:
- Single-cell RNA-seq data (confirmed by the .h5ad AnnData format files)
- Clear comparison groups (diseased vs healthy)
- Processed data ready for analysis
- Multiple disease contexts allowing perturbation-like comparisons

This type of disease vs control comparison is commonly used in perturbation studies to understand how disease states alter gene expression profiles, making it suitable for comparative analysis of perturbed vs unperturbed states.

$\boxed{yes}$
```

---

## Record 73

**Zenodo Link:** https://zenodo.org/api/records/15183541

**Title:** Bulk TCR-seq pre-processed data

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it meets the criteria for single-cell RNA-seq data with pre- and post-perturbation comparisons.

Key observations:

1. **Data Type**: The title clearly states "Bulk TCR-seq pre-processed data" - this is TCR-seq (T-cell receptor sequencing), not RNA-seq. TCR-seq focuses on analyzing T-cell receptor sequences, which is fundamentally different from gene expression profiling that RNA-seq provides.

2. **Single-cell vs Bulk**: The description explicitly mentions "bulk TCR-seq data," not single-cell data.

3. **Gene Expression**: TCR-seq data is used for analyzing immune repertoires and T-cell receptor diversity, not for measuring gene expression levels across the genome.

4. **Perturbation Context**: While there are multiple samples that could potentially represent different conditions, the fundamental issue is that this is not RNA-seq data and therefore cannot provide gene expression profiles for comparison.

Since the requirement specifically asks for "single-cell RNA-seq" data to "compare pre- and post-perturbation gene expression profiles," and this record contains bulk TCR-seq data (which doesn't measure gene expression), it does not meet the basic criteria.

$\boxed{no}$
```

---

## Record 74

**Zenodo Link:** https://zenodo.org/api/records/10947879

**Title:** A Comparison of scRNA-seq Annotation Methods Based on Experimentally Labeled Immune Cell Subtype Dataset

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation or control vs perturbation gene expression profiles.

Key observations:

1. **Title**: "A Comparison of scRNA-seq Annotation Methods Based on Experimentally Labeled Immune Cell Subtype Dataset"

2. **Focus**: This appears to be focused on comparing different computational annotation methods for scRNA-seq data, specifically for immune cell subtype identification.

3. **Content**: The title and description suggest this is about methodological comparison of annotation tools rather than perturbation studies.

4. **Dataset nature**: It mentions "experimentally labeled immune cell subtype dataset" which suggests it's focused on cell type classification rather than perturbation responses.

5. **No perturbation indication**: There's no mention of drugs, small RNA, CRISPR, or any other perturbations in the title or available metadata.

6. **Purpose**: This seems to be a benchmarking dataset for testing annotation methods, not for studying perturbation effects.

The record appears to be primarily methodological, focused on comparing annotation tools rather than studying biological perturbations and their effects on gene expression. While it contains scRNA-seq data, it doesn't appear to be designed for pre/post-perturbation or control vs perturbation comparisons.

$\boxed{no}$
```

---

## Record 75

**Zenodo Link:** https://zenodo.org/api/records/4698929

**Title:** Ultrafast TCR clustering and accurate repertoire classification using isometric transformation

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data with pre/post or control vs perturbation comparisons.

Key observations:

1. **Title**: "Ultrafast TCR clustering and accurate repertoire classification using isometric transformation"

2. **Description**: The record mentions:
   - "hcXXsXX.txt files are raw reference data containing XX healthy controls and XX COVID-19 patient samples"
   - "HC100_COVID300 files are the large reference data containing cancer, COVID-19 and multiple sclerosis patients, and healthy controls"
   - References to "TCR-seq samples"

3. **Data type**: This appears to be **TCR-seq** (T-cell receptor sequencing) data, not single-cell RNA-seq data. TCR-seq focuses on sequencing T-cell receptors to analyze immune repertoires, which is fundamentally different from scRNA-seq that measures gene expression across the genome.

4. **Comparison aspect**: While the data does include comparisons (healthy controls vs COVID-19 patients, various disease states), these are disease state comparisons rather than perturbation experiments (drug treatments, CRISPR, small RNA, etc.).

5. **File names**: The file names and descriptions all point to TCR repertoire analysis rather than gene expression profiling.

Since this record contains TCR-seq data (immune repertoire sequencing) rather than single-cell RNA-seq data (gene expression profiling), it does not meet the fundamental requirement for the search criteria.

$\boxed{no}$
```

---

## Record 76

**Zenodo Link:** https://zenodo.org/api/records/17050584

**Title:** Cardiac Immune scRNA-seq + TCR-seq in a preclinical model of ICI myocarditis

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation or control vs perturbation gene expression profiles.

Let me analyze the key components:

1. **Data type**: ✓ This is scRNA-seq + TCR-seq data from cardiac immune cells (CD45+ sorted)

2. **Comparison groups**: The record contains data from:
   - Wildtype mice (control group)
   - Lag3-/-,Pdcd1-/- double knockout mice (perturbation group)

3. **Perturbation type**: ✓ This involves genetic perturbation (CRISPR/knockout of Lag3 and Pdcd1 genes)

4. **Files available**: 
   - WT_raw_feature_bc_matrix.tar.gz (wildtype/control)
   - LAG3-PD1 DKO_raw_feature_bc_matrix.tar.gz (double knockout/perturbation)

5. **Context**: This is studying immune checkpoint inhibitor (ICI) myocarditis in a preclinical model, which is relevant for understanding perturbation effects.

The record clearly provides:
- Single-cell RNA-seq data ✓
- Control condition (wildtype) ✓
- Perturbation condition (genetic knockout) ✓
- Raw expression matrices that would allow comparison ✓

This dataset perfectly fits the criteria for comparing control vs perturbation gene expression profiles using genetic perturbation (knockout of immune checkpoint genes).

$\boxed{yes}$
```

---

## Record 77

**Zenodo Link:** https://zenodo.org/api/records/10731914

**Title:** Single-cell RNA-seq profiles of lung adenocarcinoma patients and tumor-bearing mice

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

From the description, this dataset contains:
- scRNA-seq profiles from 8 lung adenocarcinoma patients
- 4 samples from tumor-bearing mice
- Focus on studying age-related differences in immune responses and immunotherapy efficacy

The key issue is that this appears to be an observational study comparing different patient age groups and tumor samples, rather than an experimental perturbation study. The description mentions:
- "identified activated adaptive immune responses in older patients"
- "increased efficacy of immune checkpoint blockade therapy in older patients"
- Focus on "the prominent role of age when considering immunotherapy"

While the study mentions immune checkpoint blockade therapy, this appears to be analyzing retrospective clinical data about therapy efficacy rather than providing controlled pre/post treatment scRNA-seq data. The study seems focused on correlating age with immune signatures rather than tracking perturbation effects over time.

The files include cell annotations, expression matrices, and code, but there's no clear indication of paired pre/post samples or controlled perturbation experiments with proper controls.

This appears to be a comparative study between age groups and clinical outcomes rather than a controlled perturbation experiment with before/after measurements.

$\boxed{no}$
```

---

## Record 78

**Zenodo Link:** https://zenodo.org/api/records/3747336

**Title:** Single cell and immune repertoire profiling of COVID-19 patients reveal novel therapeutic candidates

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation or control vs perturbation gene expression profiles.

Let me analyze the key elements:

1. **Single-cell RNA-seq**: Yes, the title and description clearly mention "Single cell and immune repertoire profiling" and "scRNA-seq"

2. **Comparison capability**: The record contains files for both:
   - "Healthy_control_N3.tar.gz" (control group)
   - "COVID-19.tar.gz" (perturbation group - COVID-19 infected patients)

3. **Perturbation type**: While not a traditional experimental perturbation like drug treatment or CRISPR, COVID-19 infection represents a biological perturbation that significantly alters gene expression profiles

4. **Data completeness**: The files appear substantial in size and include processed data ("datasets.rds"), suggesting the data is analysis-ready

5. **Research context**: The study investigates how COVID-19 infection affects immune cell gene expression compared to healthy controls, which fits the criteria of comparing perturbed vs control states

The record provides single-cell RNA-seq data comparing healthy controls to COVID-19 patients (biological perturbation), making it suitable for pre/post or control vs perturbation analysis of gene expression profiles.

$\boxed{yes}$
```

---

## Record 79

**Zenodo Link:** https://zenodo.org/api/records/15485965

**Title:** The output files from MiXCR analysis of TCR-seq and BCR-seq data

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Key observations:

1. **Data type**: The title clearly states "The output files from MiXCR analysis of TCR-seq and BCR-seq data"
   - TCR-seq = T-cell receptor sequencing
   - BCR-seq = B-cell receptor sequencing
   - These are immune repertoire sequencing methods, NOT single-cell RNA-seq

2. **Analysis tool**: MiXCR is specifically designed for analysis of T-cell and B-cell receptor repertoires from immune repertoire sequencing data, not for gene expression analysis

3. **Content focus**: This appears to be focused on immune receptor diversity and clonality analysis rather than gene expression profiling

4. **Missing elements**: 
   - No mention of gene expression
   - No mention of perturbations, treatments, or experimental conditions
   - No indication of single-cell RNA sequencing methodology

This record contains immune repertoire sequencing data analyzed for receptor sequences, which is fundamentally different from single-cell RNA-seq data that measures gene expression levels. It does not meet the criteria for comparing pre- and post-perturbation gene expression profiles.

$\boxed{no}$
```

---

## Record 80

**Zenodo Link:** https://zenodo.org/api/records/14926201

**Title:** Data connected with "Cell signaling pathways discovery from multi-modal data"

**Verdict:** yes

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data with pre/post or control vs perturbation comparisons.

From the description, I can see this record contains data for three different studies:

1. **mc38_input_data**: Contains proteomics and phosphoproteomics data for "10 and 14 day conditions" plus a Seurat object with scRNA-seq data (mc38b.rds)

2. **5xfad_input_data**: Contains proteomics and phosphoproteomics data comparing "5X and WT conditions" - this appears to be a comparison between 5xFAD (a transgenic Alzheimer's disease model) vs wild-type controls

3. **covid_input_data**: Contains a Seurat object with scRNA-seq data from T cells, with reference to additional cohort data

The key evidence for perturbation comparisons:
- The 5xFAD dataset explicitly compares "5X vs WT conditions" - this is a genetic perturbation (transgenic vs wild-type)
- The mc38 dataset compares different time conditions (10 vs 14 days), which could represent a temporal perturbation
- There are Seurat objects containing scRNA-seq data for at least two of the datasets

The record clearly contains single-cell RNA-seq data (Seurat objects) and includes at least one clear control vs perturbation comparison (5xFAD vs WT), which fits the criteria for comparing gene expression profiles before/after or control vs perturbation.

$\boxed{yes}$
```

---

## Record 81

**Zenodo Link:** https://zenodo.org/api/records/10789343

**Title:** Microenvironment characteristics and molecular classification in pheochromocytoma patients

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- vs post-perturbation or control vs perturbation comparisons.

Let me analyze the key aspects:

**Title and Description Analysis:**
- The study is about "Microenvironment characteristics and molecular classification in pheochromocytoma patients"
- It involves single-cell RNA sequencing on 16 tissues from 5 PCC patients (4 sporadic unclassified + 1 hereditary VHL syndrome)
- The focus is on characterizing tumor heterogeneity, molecular classification, and microenvironment features

**Study Design:**
- This appears to be a comparative study between different patient samples and tissue types
- Files show samples labeled as "T" (tumor) and "A" (adjacent/normal tissue) from patients P1-P5
- This suggests tumor vs adjacent normal tissue comparisons are possible

**Perturbation Criteria Assessment:**
The user is looking for data that enables pre/post-perturbation or control vs perturbation comparisons with interventions like drugs, small RNA, CRISPR, etc.

However, this study:
- Does not involve any experimental perturbations (no drug treatments, CRISPR, small RNA interventions)
- Is a natural disease state comparison (tumor vs adjacent normal tissue)
- Focuses on characterizing existing tumor biology rather than experimental perturbations

While this dataset contains valuable single-cell RNA-seq data comparing tumor vs normal adjacent tissue, it does not involve experimental perturbations as specified in the user's criteria. The comparisons are between natural disease states rather than controlled experimental interventions.

$\boxed{no}$
```

---

## Record 82

**Zenodo Link:** https://zenodo.org/api/records/14241784

**Title:** Replication Data for: Precision Oncology, Signaling Pathways Reprogramming and Targeted Therapy: A Holistic Approach to Molecular Cancer Therapeutics

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Let me analyze the key aspects:

1. **Title and Description**: This is about "Precision Oncology, Signaling Pathways Reprogramming and Targeted Therapy" - it appears to be a review/theoretical paper rather than an experimental dataset.

2. **Content Analysis**: The description indicates this is a comprehensive review article explaining "foundations and frontiers of precision oncology" and discussing molecular technologies, but it doesn't mention any experimental data generation.

3. **Files**: The files listed are:
   - PDF documents (review paper, tables/figures, supplementary files)
   - Word document 
   - No mention of data files typical of scRNA-seq datasets (like .h5, .csv, .tsv, .mtx files, or processed count matrices)

4. **Keywords**: Include "Gene Mutation", "Cancer Genomics", "p53", "K-Ras", "C-Myc", "Bcl-2", "Cancer Stem Cells", "Targeted Therapy" - these are general cancer biology terms, not specific to single-cell RNA sequencing or perturbation experiments.

5. **Methods**: The methods section discusses TCGA data analysis and computational approaches, but makes no mention of single-cell RNA sequencing experiments or perturbation studies.

6. **Related identifiers**: Point to preprints and other theoretical/review publications, not experimental datasets.

This appears to be replication data for a review paper about precision oncology rather than an experimental dataset containing single-cell RNA-seq data with perturbation experiments. There's no indication of actual scRNA-seq data, perturbation experiments, or the ability to compare pre/post-perturbation gene expression profiles.

$\boxed{no}$
```

---

## Record 83

**Zenodo Link:** https://zenodo.org/api/records/14868137

**Title:** 3k PBMCs from a healthy donor

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows for pre- and post-perturbation or control vs perturbation comparisons.

Key observations from the record:

1. **Title**: "3k PBMCs from a healthy donor"
2. **Description**: Contains scRNA-seq data of 3,000 PBMCs from a **healthy donor**
3. **Data source**: Standard 10x Genomics dataset, processed with Cell Ranger
4. **Files**: Only contains filtered and raw count matrices (no indication of multiple conditions)
5. **Study design**: This appears to be a single condition dataset from healthy PBMCs with no mention of any perturbations, treatments, drugs, CRISPR, small RNA, or control vs treatment comparisons

The description explicitly states this is data from "a healthy donor" and mentions it's useful for "immune cell profiling" and "bioinformatics pipeline benchmarking" - suggesting this is a reference/control dataset rather than a perturbation study.

There is no indication in the title, description, or file structure that this dataset includes:
- Multiple time points (pre/post perturbation)
- Multiple conditions (control vs treatment)
- Any type of perturbation (drug, CRISPR, small RNA, etc.)

This appears to be a single-condition reference dataset rather than a perturbation study that would allow for the desired comparisons.

$\boxed{no}$
```

---

## Record 84

**Zenodo Link:** https://zenodo.org/api/records/15407540

**Title:** Code, data and analysis for construction and network analysis of chemokine signalling networks in inflammatory disease and further structural analysis of chemokine network inhibitors with AF3

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to evaluate whether it contains single-cell RNA-seq data that allows for pre/post or control/perturbation comparisons.

Key observations:

1. **Contains scRNA-seq component**: The description mentions "1. scRNA-seq" as the first step in the analysis pipeline, and references GEO datasets (GSE173706_RAW, GSE202379_RAW, GSE214695_RAW, GSE234077_RAW) that need to be downloaded for scRNA-seq analysis.

2. **Focus on chemokine signaling networks**: The title and description indicate this is about "chemokine signalling networks in inflammatory disease" and includes "structural analysis of chemokine network inhibitors."

3. **Drug analysis component**: The pipeline includes steps 7-8 specifically for "drugs" and "create_drugs_comparison_fig", suggesting there may be drug perturbation analysis.

4. **Network and inhibitor analysis**: The study appears to analyze chemokine network inhibitors, which could involve perturbation experiments.

However, there are some concerns:

- The record doesn't explicitly state that it contains pre/post perturbation comparisons in the scRNA-seq data
- The main focus seems to be on network analysis and structural modeling rather than perturbation experiments
- The actual scRNA-seq data needs to be downloaded separately from GEO

While this record contains scRNA-seq analysis and mentions drugs/inhibitors, it's not entirely clear from the description whether the scRNA-seq component specifically involves pre/post perturbation comparisons. The focus appears more on network construction and analysis rather than perturbation studies. Given that false negatives are tolerable and I should be conservative about inclusion, I cannot be certain this meets the specific criteria.

$\boxed{no}$
```

---

## Record 85

**Zenodo Link:** https://zenodo.org/api/records/14977277

**Title:** Title: Exploring Hidden Reservoirs and Genetic Modulation of HIV: Emerging Approaches

**Verdict:** no

**Full Response:**
```
Looking at this Zenodo record, I need to assess whether it contains single-cell RNA-seq data that allows comparison of pre- and post-perturbation gene expression profiles.

Let me analyze the key aspects:

1. **Content**: This is a theoretical/hypothetical research paper about HIV reservoirs and potential therapeutic approaches. The description mentions "hypothetical explorations" and states the contents "represent potential research possibilities and are not presented as established scientific conclusions."

2. **Data type**: The record contains only a single PDF file (hiv.pdf, 342KB). There are no actual datasets, no single-cell RNA-seq data files, no expression matrices, or any experimental data.

3. **Methodology**: While the paper discusses various experimental approaches (ChIP-seq, RNA-seq, CRISPR editing, etc.), these are only suggested experiments, not actual performed experiments with available data.

4. **Perturbation comparison**: Although the paper theoretically discusses perturbations like CRISPR editing, microRNA delivery, and drug treatments, there is no actual experimental data comparing pre- and post-perturbation states.

5. **Resource type**: This is classified as a "Dataset" but appears to be purely a theoretical paper without any accompanying experimental data.

This record does not contain any actual single-cell RNA-seq data, let alone data that would allow for pre/post-perturbation comparisons. It's a theoretical paper discussing potential research directions rather than a data repository.

$\boxed{no}$
```

---

