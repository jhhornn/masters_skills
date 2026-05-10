# Sequence Analysis Tools Guide

## 1. BLAST (Basic Local Alignment Search Tool)

### Which BLAST Program?

| Program | Query | Database | Use When |
|---------|-------|----------|----------|
| **blastn** | Nucleotide | Nucleotide | DNA vs DNA (exact match search) |
| **blastp** | Protein | Protein | Protein vs protein (homology search) |
| **blastx** | Nucleotide (translated) | Protein | You have DNA, want to find protein homologs |
| **tblastn** | Protein | Nucleotide (translated) | You have protein, searching in DNA database |
| **tblastx** | Nucleotide (translated) | Nucleotide (translated) | Both translated — very slow, rarely used |

### Interpreting BLAST Output

| Metric | What It Means | Good Value |
|--------|--------------|------------|
| **E-value** | Expected number of hits by chance | < 1e-5 (significant), < 1e-50 (highly significant) |
| **Identity %** | Percentage of identical residues in alignment | >90% = very close homolog |
| **Query Coverage** | How much of your query aligned | >90% = good full-length match |
| **Score (bits)** | Alignment quality score | Higher = better |
| **Gaps** | Insertions/deletions in alignment | Fewer = better alignment |

### E-value interpretation:
- **E < 1e-50**: Virtually identical or very close homolog
- **1e-50 to 1e-10**: Clear homolog, same protein family
- **1e-10 to 1e-5**: Probable homolog, distant relationship
- **E > 1e-5**: May be spurious — investigate carefully
- **E > 1**: Not significant

---

## 2. Sequence Alignment

### Pairwise Alignment
| Type | Use | Algorithm | Tool |
|------|-----|-----------|------|
| **Global** | Align full-length sequences (similar length) | Needleman-Wunsch | EMBOSS Needle |
| **Local** | Find best matching region | Smith-Waterman | EMBOSS Water, BLAST |

### Multiple Sequence Alignment (MSA)
| Tool | Speed | Accuracy | Use When |
|------|-------|----------|----------|
| **ClustalW/Omega** | Medium | Good | Standard MSA, up to hundreds of sequences |
| **MUSCLE** | Fast | Good | Large datasets |
| **MAFFT** | Fast | Very good | Best general-purpose choice |
| **T-Coffee** | Slow | Excellent | When accuracy is critical, small datasets |

### Interpreting Alignment
- **Identical positions**: Same residue in all/most sequences → conserved (functionally important)
- **Conservative substitutions**: Similar amino acids (e.g., I→L, D→E) → function likely preserved
- **Gaps**: Insertions or deletions — may indicate structural differences
- **Consensus sequence**: Most common residue at each position

---

## 3. Open Reading Frame (ORF) Finding

### Rules for ORF identification:
1. Start codon: **ATG** (methionine)
2. Read in triplets (codons) from start
3. Stop codons: **TAA**, **TAG**, **TGA**
4. ORF = ATG to stop codon in the same reading frame
5. Check all **6 reading frames** (3 forward + 3 reverse complement)

### Tools:
- **NCBI ORFfinder**: ncbi.nlm.nih.gov/orffinder/
- **ExPASy Translate**: web.expasy.org/translate/
- **Getorf** (EMBOSS): command-line ORF finder

### Which ORF is the real gene?
- Usually the **longest ORF** (but not always)
- Check for **Kozak sequence** around ATG (vertebrates): gcc(A/G)ccATGG
- BLAST the predicted protein to confirm identity
- Check for signal peptide, conserved domains

---

## 4. Restriction Enzyme Analysis

### Common restriction enzymes:

| Enzyme | Recognition Site | Cut | Ends |
|--------|-----------------|-----|------|
| EcoRI | G↓AATTC | 5' overhang | Sticky |
| BamHI | G↓GATCC | 5' overhang | Sticky |
| HindIII | A↓AGCTT | 5' overhang | Sticky |
| NotI | GC↓GGCCGC | 5' overhang | Sticky (8-cutter, rare) |
| XhoI | C↓TCGAG | 5' overhang | Sticky |
| SmaI | CCC↓GGG | Blunt | Blunt |
| EcoRV | GAT↓ATC | Blunt | Blunt |
| PstI | CTGCA↓G | 3' overhang | Sticky |
| KpnI | GGTAC↓C | 3' overhang | Sticky |

### Tools:
- **NEBcutter**: nc2.neb.com/NEBcutter/
- **RestrictionMapper**: restrictionmapper.org
- **Webcutter**: rna.lundberg.gu.se/cutter2/

---

## 5. DNA ↔ Protein Translation

### The Genetic Code (Standard)

| | U | C | A | G |
|---|---|---|---|---|
| **U** | Phe(F) | Ser(S) | Tyr(Y) | Cys(C) |
| | Phe(F) | Ser(S) | Tyr(Y) | Cys(C) |
| | Leu(L) | Ser(S) | **Stop** | **Stop** |
| | Leu(L) | Ser(S) | **Stop** | Trp(W) |
| **C** | Leu(L) | Pro(P) | His(H) | Arg(R) |
| | Leu(L) | Pro(P) | His(H) | Arg(R) |
| | Leu(L) | Pro(P) | Gln(Q) | Arg(R) |
| | Leu(L) | Pro(P) | Gln(Q) | Arg(R) |
| **A** | Ile(I) | Thr(T) | Asn(N) | Ser(S) |
| | Ile(I) | Thr(T) | Asn(N) | Ser(S) |
| | Ile(I) | Thr(T) | Lys(K) | Arg(R) |
| | **Met(M)/Start** | Thr(T) | Lys(K) | Arg(R) |
| **G** | Val(V) | Ala(A) | Asp(D) | Gly(G) |
| | Val(V) | Ala(A) | Asp(D) | Gly(G) |
| | Val(V) | Ala(A) | Glu(E) | Gly(G) |
| | Val(V) | Ala(A) | Glu(E) | Gly(G) |

### Key concepts:
- **Degeneracy**: Multiple codons for same amino acid (especially at 3rd position — wobble)
- **Start codon**: AUG (ATG in DNA) — codes for Met
- **Stop codons**: UAA (ochre), UAG (amber), UGA (opal)
- **Reading frame**: Determined by start codon position

---

## 6. Conserved Domain / Motif Search

| Tool | What It Finds |
|------|--------------|
| **NCBI CDD** (Conserved Domain Database) | Protein domains and functional sites |
| **Pfam** | Protein families and domains |
| **InterPro** | Integrates multiple domain databases |
| **PROSITE** | Protein motifs and patterns |
| **SignalP** | Signal peptides (secretion signals) |
| **TMHMM** | Transmembrane domains |
| **NetPhos** | Phosphorylation sites |
