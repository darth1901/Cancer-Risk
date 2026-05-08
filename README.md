# Genomic Cancer Subtype Classification — Kidney Cancers

A machine learning pipeline to classify kidney cancer subtypes (KICH, KIRC, KIRP) using gene expression data from The Cancer Genome Atlas (TCGA).

## Overview

This project explores whether gene expression profiles — particularly circadian clock genes — can distinguish between kidney cancer subtypes. The pipeline processes raw HiSeqV2 expression data, performs statistical feature selection, and trains an SVM classifier.

## Pipeline

1. **Data Processing** (`data_processing.py`, `cleanup.py`, `prep_full_data.py`) — Loads raw TCGA expression data for KICH, KIRC, and KIRP subtypes. Cleans barcodes and merges datasets with tumor labels.

2. **Feature Selection** (`pipeline.py`) — Z-scores expression levels across all genes, runs independent t-tests between tumor types, and ranks genes by statistical significance. Selects the top 200 differentially expressed genes. Additionally, analyzes 14 circadian clock genes (CLOCK, ARNTL, CRY1, PER1, etc.), assigns softmax-weighted importance scores based on p-values, and combines the top 100 non-clock genes with the 11 most significant clock genes into a final feature set.

3. **Analysis** (`z_score_comp.py`) — PCA visualization, volcano plots for differential expression, and correlation analysis across all three tumor pair combinations.

4. **Classification** (`svm.py`, `svm_raw.py`) — Trains an SVM classifier (with and without feature scaling) on the selected gene features. Evaluates with confusion matrices and ROC curves.

## Results

### PCA — Tumor Subtype Separation
![PCA KICH vs KIRC](plots/PCA_KICH_vs_KIRC.png)

### Volcano Plots — Differential Expression
![Volcano KICH vs KIRC](plots/Volcano_KICH_vs_KIRC.png)

### SVM Classification
![Confusion Matrix](plots/SVM_Confusion_Matrix.png)
![ROC Curve](plots/SVM_ROC_Curve.png)

## Data

Expression data sourced from [TCGA](https://www.cancer.gov/ccg/research/genome-sequencing/tcga) via the UCSC Xena browser. Raw data files are not included in this repository due to size (~150MB). To reproduce, download HiSeqV2 expression files for KICH, KIRC, and KIRP from TCGA.

## Tools Used

Python, pandas, NumPy, scikit-learn, SciPy, matplotlib, seaborn

## Acknowledgements

Built as part of the Postman Neurotech Club, BITS Pilani.
