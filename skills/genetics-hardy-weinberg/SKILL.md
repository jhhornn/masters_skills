---
name: genetics-hardy-weinberg
description: 'Calculate and test Hardy-Weinberg equilibrium for population genetics. Use when: allele frequencies, genotype frequencies, carrier frequency, HWE chi-square test. Triggers: "Hardy-Weinberg", "allele frequency", "genotype frequency", "p and q", "carrier frequency", "population genetics", "HWE", "p² + 2pq + q²".'
---

# Hardy-Weinberg Equilibrium Analysis

## When to Use
- Calculating allele or genotype frequencies from population data
- Testing whether a population is in Hardy-Weinberg equilibrium
- Estimating carrier frequency for a recessive disease
- Population genetics problem sets
- Understanding evolutionary forces that disrupt HWE

## Procedure
1. Ask the user for their data:
   - Genotype counts, OR allele counts, OR disease prevalence
2. Calculate allele frequencies (p and q)
3. Calculate expected genotype frequencies under HWE
4. If genotype counts given: perform chi-square goodness-of-fit test
5. Interpret results using [HWE formulas](./references/hwe-formulas.md)
6. If not in HWE, discuss which forces might be acting

## Output Format
- **Allele Frequencies**: p = , q =
- **Expected Genotype Frequencies**: p², 2pq, q²
- **Expected Counts**: (if testing)
- **Chi-square Test**: χ², df = 1, p-value
- **Conclusion**: In HWE or not, with interpretation
- **Carrier Frequency**: 2pq (if clinically relevant)
