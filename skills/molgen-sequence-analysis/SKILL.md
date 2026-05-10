---
name: molgen-sequence-analysis
description: 'Guide sequence analysis tasks including BLAST searches, sequence alignment, ORF finding, and motif analysis. Use when: analyzing DNA/RNA/protein sequences, running BLAST, aligning sequences, finding open reading frames, restriction mapping. Triggers: "BLAST", "sequence alignment", "ORF", "open reading frame", "restriction map", "sequence analysis", "translate sequence", "ClustalW", "multiple alignment", "sequence homology".'
---

# Sequence Analysis Guide

## When to Use
- Analyzing a DNA, RNA, or protein sequence
- Planning or interpreting a BLAST search
- Finding ORFs in a sequence
- Performing sequence alignment
- Identifying restriction enzyme sites
- Translating DNA to protein

## Procedure
1. Ask the user for:
   - The sequence (or accession number)
   - What they want to do (identify, compare, find features)
   - Organism (if relevant)
2. Guide them through the appropriate analysis using [tools guide](./references/tools-guide.md)
3. Explain how to interpret the results
4. If they provide output, help them understand it

## Output Format
- **Analysis Plan**: Which tools/steps to use in order
- **Step-by-step Instructions**: With the specific tool and parameters
- **How to Interpret**: What the key numbers mean (E-value, identity %, coverage)
- **Biological Significance**: What the results mean for their question
