---
name: molgen-gene-expression
description: 'Analyze and interpret gene expression data including RT-PCR, qPCR, microarray, and RNA-seq. Use when: analyzing differential expression, calculating fold change, delta-delta Ct, interpreting heatmaps, gene expression normalization. Triggers: "gene expression", "qPCR", "delta delta Ct", "fold change", "RNA-seq", "microarray", "differential expression", "housekeeping gene", "reference gene", "normalize expression".'
---

# Gene Expression Analysis

## When to Use
- Analyzing qPCR data (delta-delta Ct method)
- Interpreting differential gene expression results
- Understanding RNA-seq or microarray output
- Designing a gene expression experiment
- Normalizing expression data

## Procedure
1. Ask the user for:
   - Method (qPCR, RNA-seq, microarray)
   - Data they have (Ct values, FPKM, counts, fold changes)
   - Experimental design (groups, replicates, controls)
2. Guide analysis using [analysis pipeline](./references/analysis-pipeline.md)
3. Perform or explain calculations (ΔΔCt, fold change, statistical tests)
4. Help interpret results in biological context

## Output Format
- **Method Used**: Analysis approach and justification
- **Calculations**: Step-by-step (shown with formulas and numbers)
- **Results Table**: Gene, fold change, p-value, significance
- **Interpretation**: What's upregulated/downregulated and what it means
- **Quality Notes**: Normalization method, replicate consistency, caveats
