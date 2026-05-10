# Gene Expression Analysis Pipeline

## 1. qPCR Analysis (ΔΔCt Method — Livak Method)

### The ΔΔCt Formula

**Step 1: Calculate ΔCt for each sample**
$$\Delta Ct = Ct_{target} - Ct_{reference}$$

Where reference = housekeeping gene (e.g., GAPDH, β-actin, 18S rRNA)

**Step 2: Calculate ΔΔCt**
$$\Delta\Delta Ct = \Delta Ct_{treatment} - \Delta Ct_{control}$$

**Step 3: Calculate fold change**
$$\text{Fold Change} = 2^{-\Delta\Delta Ct}$$

### Interpretation:
| Fold Change | ΔΔCt | Meaning |
|-------------|-------|---------|
| 1 | 0 | No change |
| 2 | −1 | 2-fold upregulation |
| 4 | −2 | 4-fold upregulation |
| 0.5 | +1 | 2-fold downregulation |
| 0.25 | +2 | 4-fold downregulation |

### Assumptions of ΔΔCt:
1. Amplification efficiency of target and reference genes are approximately equal (~100%, within 5%)
2. Reference gene expression is stable across conditions
3. Template amounts are in the linear dynamic range

### If efficiencies are NOT equal, use Pfaffl method:
$$\text{Ratio} = \frac{(E_{target})^{\Delta Ct_{target}(control - sample)}}{(E_{ref})^{\Delta Ct_{ref}(control - sample)}}$$

Where E = amplification efficiency (calculated from standard curve: $E = 10^{-1/slope}$)

### Checking efficiency:
- Generate standard curve (serial dilutions, usually 5-point, 10-fold dilutions)
- Plot Ct vs log(concentration)
- Slope should be −3.32 (for 100% efficiency)
- Acceptable range: 90–110% efficiency (slope between −3.58 and −3.10)
- R² should be >0.99

---

## 2. Reference Gene Selection

### Common Reference Genes

| Gene | Full Name | Notes |
|------|-----------|-------|
| **GAPDH** | Glyceraldehyde-3-phosphate dehydrogenase | Most common; varies with metabolic state |
| **ACTB** (β-actin) | Beta-actin | Common; varies with cell motility changes |
| **18S rRNA** | 18S ribosomal RNA | Very abundant; may need dilution |
| **HPRT1** | Hypoxanthine phosphoribosyltransferase 1 | Good for low-expression studies |
| **RPL13A** | Ribosomal protein L13a | Stable in many tissues |
| **B2M** | Beta-2-microglobulin | Stable; varies with immune activation |
| **TBP** | TATA-binding protein | Low expression, good stability |

### Best practice:
- Use **2–3 reference genes** and take geometric mean
- Validate stability using **GeNorm**, **NormFinder**, or **BestKeeper** algorithms
- Never assume a reference gene is stable without checking

---

## 3. RNA-seq Analysis Overview

### Typical Pipeline:
```
Raw reads (FASTQ)
    ↓ Quality control (FastQC)
    ↓ Trimming (Trimmomatic / fastp)
    ↓ Alignment (STAR / HISAT2)
    ↓ Quantification (featureCounts / HTSeq)
    ↓ Normalization (DESeq2 / edgeR)
    ↓ Differential expression testing
    ↓ Visualization (volcano plot, heatmap, MA plot)
    ↓ Pathway analysis (GSEA, GO enrichment)
```

### Normalization Methods:

| Method | Tool | What It Accounts For |
|--------|------|---------------------|
| **TPM** (Transcripts Per Million) | General | Gene length + sequencing depth |
| **RPKM/FPKM** | Older method | Gene length + sequencing depth |
| **CPM** (Counts Per Million) | edgeR | Sequencing depth only |
| **DESeq2 normalization** | DESeq2 | Library size + composition bias |
| **TMM** (Trimmed Mean of M-values) | edgeR | Library size + composition bias |

**Key rule**: Use TPM for comparing genes within a sample. Use DESeq2/TMM normalized counts for comparing between samples.

### Interpreting Differential Expression:
| Criterion | Threshold | Meaning |
|-----------|-----------|---------|
| **Adjusted p-value** (padj / FDR) | < 0.05 | Statistically significant after multiple testing correction |
| **Log2 fold change** | > 1 or < −1 | At least 2-fold change |
| **Both criteria met** | padj < 0.05 AND \|log2FC\| > 1 | Differentially expressed gene (DEG) |

### Volcano Plot:
- X-axis: log2(fold change)
- Y-axis: −log10(adjusted p-value)
- Top-right: significantly upregulated
- Top-left: significantly downregulated
- Bottom/center: not significant

---

## 4. Statistical Testing for Expression Data

| Data Type | Test | When |
|-----------|------|------|
| qPCR ΔCt values (2 groups) | t-test on ΔCt values | Normal data, 2 groups |
| qPCR ΔCt values (3+ groups) | ANOVA on ΔCt values | Normal data, 3+ groups |
| qPCR (non-normal / small n) | Mann-Whitney / Kruskal-Wallis | Small sample size |
| RNA-seq counts | DESeq2 (Wald test) or edgeR | Count data, negative binomial model |
| Microarray | limma (moderated t-test) | Log2-transformed intensity values |

**Important**: Statistical tests should be performed on **ΔCt values** (normally distributed), NOT on fold changes (which are on a ratio scale and skewed).

---

## 5. Pathway / Enrichment Analysis

| Analysis | What It Does | Tools |
|----------|-------------|-------|
| **GO enrichment** | Finds overrepresented Gene Ontology terms | DAVID, clusterProfiler, Enrichr |
| **KEGG pathway** | Maps genes to metabolic/signaling pathways | KEGG, clusterProfiler |
| **GSEA** | Tests if a gene set is enriched at top/bottom of ranked list | GSEA (Broad Institute) |
| **STRING** | Protein-protein interaction networks | string-db.org |
| **Reactome** | Pathway analysis | reactome.org |

### GO has three categories:
1. **Biological Process (BP)**: What the gene does (e.g., "apoptotic process")
2. **Molecular Function (MF)**: Biochemical activity (e.g., "kinase activity")
3. **Cellular Component (CC)**: Where in the cell (e.g., "nucleus")
