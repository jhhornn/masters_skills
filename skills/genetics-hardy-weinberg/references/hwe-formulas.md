# Hardy-Weinberg Equilibrium Formulas

## The Hardy-Weinberg Principle

In a large, randomly mating population with no evolutionary forces acting, allele and genotype frequencies remain constant across generations.

### For a two-allele system (A and a):

**Allele frequencies:**
$$p + q = 1$$
- $p$ = frequency of dominant allele (A)
- $q$ = frequency of recessive allele (a)

**Genotype frequencies:**
$$p^2 + 2pq + q^2 = 1$$
- $p^2$ = frequency of AA (homozygous dominant)
- $2pq$ = frequency of Aa (heterozygous / carriers)
- $q^2$ = frequency of aa (homozygous recessive / affected for AR disease)

---

## Common Calculations

### Given: disease prevalence (autosomal recessive)
1. $q^2$ = prevalence of affected individuals
2. $q = \sqrt{q^2}$
3. $p = 1 - q$
4. Carrier frequency = $2pq$

**Example**: CF prevalence = 1/2500
- $q^2 = 1/2500$, so $q = 1/50$
- $p = 49/50$
- Carrier frequency = $2 \times (49/50) \times (1/50) = 98/2500 ≈ 1/25$

### Given: genotype counts
1. Count alleles: total alleles = 2N
2. $p$ = (2 × AA count + Aa count) / 2N
3. $q$ = (2 × aa count + Aa count) / 2N
4. Expected counts under HWE: $p^2 \times N$, $2pq \times N$, $q^2 \times N$

---

## Chi-Square Test for HWE

$$\chi^2 = \sum \frac{(O_i - E_i)^2}{E_i}$$

| Genotype | Observed (O) | Expected (E) | (O−E)²/E |
|----------|-------------|--------------|-----------|
| AA | $O_{AA}$ | $p^2 \times N$ | |
| Aa | $O_{Aa}$ | $2pq \times N$ | |
| aa | $O_{aa}$ | $q^2 \times N$ | |

- **df = 1** (3 genotypes − 1 estimated parameter − 1)
- **Critical value at α = 0.05**: χ² = 3.84
- If χ² > 3.84 → reject HWE → population NOT in equilibrium

---

## HWE Assumptions (Conditions Required)

| Assumption | Violation | Effect on Frequencies |
|---|---|---|
| **Large population** | Genetic drift (small N) | Random fluctuation of allele freq |
| **Random mating** | Assortative mating, inbreeding | ↑ homozygotes, ↓ heterozygotes |
| **No mutation** | Mutation | Slow change in allele freq |
| **No migration** | Gene flow | Changes allele freq toward source |
| **No selection** | Natural selection | Favored alleles increase |

### Detecting departure from HWE:
- **Excess homozygotes**: Suggests inbreeding, population substructure (Wahlund effect), or selection
- **Excess heterozygotes**: Suggests heterozygote advantage (balancing selection) or negative assortative mating

---

## Multi-Allele System

For 3 alleles (e.g., ABO blood group with $I^A$, $I^B$, $i$):

$$p + q + r = 1$$

Genotype frequencies:
$$p^2 + q^2 + r^2 + 2pq + 2pr + 2qr = 1$$

### ABO Blood Group Example

| Phenotype | Genotypes | Frequency |
|-----------|-----------|-----------|
| A | $I^A I^A$ or $I^A i$ | $p^2 + 2pr$ |
| B | $I^B I^B$ or $I^B i$ | $q^2 + 2qr$ |
| AB | $I^A I^B$ | $2pq$ |
| O | $ii$ | $r^2$ |

To find allele frequencies from phenotype frequencies:
1. $r = \sqrt{f(O)}$
2. $p = 1 - \sqrt{f(B) + f(O)}$
3. $q = 1 - \sqrt{f(A) + f(O)}$

---

## X-Linked Hardy-Weinberg

For X-linked loci:
- **Females** (XX): genotype frequencies follow standard HWE ($p^2$, $2pq$, $q^2$)
- **Males** (XY): genotype frequencies = allele frequencies ($p$, $q$)

**Implication**: Males express X-linked recessive traits at frequency $q$, females at $q^2$.

Example: Color blindness ($q$ = 0.08)
- Male prevalence: 8%
- Female prevalence: 0.64%

---

## Inbreeding Coefficient (F)

$$F = \frac{2pq_{expected} - 2pq_{observed}}{2pq_{expected}}$$

Or equivalently:
$$\text{Genotype frequencies with inbreeding:}$$
- AA: $p^2 + Fpq$
- Aa: $2pq(1 - F)$
- aa: $q^2 + Fpq$

$F$ ranges from 0 (random mating) to 1 (complete inbreeding).

### Common F values:
| Relationship | F |
|---|---|
| Self-fertilization | 1/2 |
| Sibling × Sibling | 1/4 |
| First cousins | 1/16 |
| Second cousins | 1/64 |
| Random mating | 0 |
