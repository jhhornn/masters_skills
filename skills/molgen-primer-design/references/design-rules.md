# PCR Primer Design Rules

## Essential Criteria

| Parameter | Ideal Range | Acceptable Range |
|-----------|-------------|------------------|
| **Length** | 18–22 nt | 15–30 nt |
| **GC Content** | 40–60% | 35–65% |
| **Melting Temperature (Tm)** | 55–65°C | 50–70°C |
| **Tm Difference (Fwd vs Rev)** | < 2°C | < 5°C |
| **3' End** | End with G or C (GC clamp) | Avoid >3 G/C at 3' end |
| **Amplicon Size** | 100–500 bp (standard PCR) | Up to 10 kb (long-range) |

---

## Melting Temperature Calculations

### Basic formula (for primers < 14 nt — NOT recommended for real use):
$$T_m = 2(A+T) + 4(G+C)$$

### Wallace rule (reasonable for 14–20 nt):
$$T_m = 64.9 + 41 \times \frac{(G+C - 16.4)}{N}$$

Where N = primer length.

### Nearest-neighbor method (most accurate — use this):
$$T_m = \frac{\Delta H}{\Delta S + R \times \ln(C_T/4)} - 273.15$$

Where:
- ΔH = sum of nearest-neighbor enthalpies
- ΔS = sum of nearest-neighbor entropies
- R = 1.987 cal/(mol·K)
- $C_T$ = total primer concentration (typically 250 nM)
- Salt correction applied separately

**Practical recommendation**: Use online tools (Primer3, IDT OligoAnalyzer) for Tm — they use the nearest-neighbor method with salt corrections.

---

## Design Rules Checklist

### DO:
- [x] Start design from the 3' end of the target region
- [x] End with 1–2 G/C bases (GC clamp) for strong 3' binding
- [x] Ensure no runs of >4 identical nucleotides (e.g., AAAAA)
- [x] Ensure no di-nucleotide repeats >4 (e.g., ATATATAT)
- [x] Check for self-complementarity (hairpins) — ΔG should be > −2 kcal/mol
- [x] Check for primer-dimer potential (3' complementarity between Fwd and Rev)
- [x] Verify specificity with BLAST (NCBI Primer-BLAST)
- [x] For cDNA: span an exon-exon junction (to avoid genomic DNA amplification)

### DON'T:
- [ ] Don't have >3 G/C in last 5 bases at 3' end (too strong, non-specific priming)
- [ ] Don't have runs of >4 same base
- [ ] Don't have Tm below 50°C or above 70°C
- [ ] Don't design in repetitive regions
- [ ] Don't design in SNP locations (unless that's the target)

---

## Special Applications

### qPCR Primers
- Amplicon size: 70–200 bp (shorter is better)
- Tm: 58–62°C (narrower range for precise annealing)
- Must work at 60°C annealing (standard qPCR protocol)
- Must pass melt curve (single peak)
- Span exon junction if measuring mRNA

### Cloning Primers
- Add restriction site at 5' end + 2–6 nt overhang (for enzyme cutting)
- Format: 5'-[overhang]-[restriction site]-[gene-specific sequence]-3'
- Only the gene-specific portion determines annealing Tm
- Overhang examples: 6 nt is usually sufficient

### Mutagenesis Primers
- Mutation should be in the middle of the primer
- 10–15 nt of complementary sequence on each side of the mutation
- Higher Tm needed (≥78°C by nearest-neighbor for QuikChange protocol)

---

## Primer-Dimer Check

### Self-dimer (same primer annealing to itself):
- Check for >4 consecutive complementary bases, especially at 3' end

### Cross-dimer (forward annealing to reverse):
- Check the 3' ends of both primers for complementarity
- Even 2–3 bases of 3' complementarity can cause problems

### ΔG threshold:
- Self-dimer ΔG should be > −5 kcal/mol
- Cross-dimer ΔG should be > −5 kcal/mol
- 3' end dimer ΔG should be > −2 kcal/mol

---

## Online Tools Reference

| Tool | URL | Best For |
|------|-----|----------|
| **Primer3** | primer3.ut.ee | General primer design |
| **NCBI Primer-BLAST** | ncbi.nlm.nih.gov/tools/primer-blast/ | Specificity check |
| **IDT OligoAnalyzer** | idtdna.com/calc/analyzer | Tm, hairpin, dimer analysis |
| **UCSC In-Silico PCR** | genome.ucsc.edu/cgi-bin/hgPcr | Virtual PCR on genome |
| **NetPrimer** | premierbiosoft.com/netprimer | Comprehensive primer analysis |

---

## Troubleshooting Failed PCR

| Problem | Possible Primer Cause | Fix |
|---------|----------------------|-----|
| No product | Tm too high/low, primer dimers, wrong orientation | Redesign, gradient PCR |
| Multiple bands | Non-specific priming, low Tm | Increase Ta, redesign, use BLAST |
| Primer dimer band (small ~50 bp) | 3' complementarity | Redesign 3' ends, reduce primer concentration |
| Smear | Degraded template or excessive cycling | Check template quality |
| Weak band | Suboptimal Ta, low template | Optimize Ta, increase template |
