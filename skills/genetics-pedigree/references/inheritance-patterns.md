# Inheritance Patterns Quick Reference

## Notation
- **A** = dominant allele, **a** = recessive allele
- **Xᴬ** = X-linked dominant, **Xᵃ** = X-linked recessive
- Affected individuals are shaded in pedigrees
- Carriers (heterozygotes) shown as half-shaded or with a dot

---

## Pattern Recognition Decision Tree

```
Are unaffected parents producing affected children?
├── YES → Likely RECESSIVE
│   ├── Are affected individuals both male and female (roughly equal)?
│   │   ├── YES → AUTOSOMAL RECESSIVE
│   │   └── NO (mostly males) → X-LINKED RECESSIVE
│   └── Is there consanguinity? → Strengthens recessive hypothesis
└── NO (affected parent in every generation)
    ├── → Likely DOMINANT
    ├── Is there male-to-male transmission?
    │   ├── YES → AUTOSOMAL DOMINANT
    │   └── NO → Could be X-LINKED DOMINANT or autosomal
    └── Does father pass to all daughters? → X-LINKED DOMINANT
```

---

## Autosomal Dominant (AD)

| Feature | Detail |
|---------|--------|
| **Genotype of affected** | Aa (heterozygous, usually) |
| **Key pattern** | Appears in every generation (vertical transmission) |
| **Affected parent required** | Yes (unless new mutation) |
| **Both sexes affected equally** | Yes |
| **Male-to-male transmission** | Yes (distinguishes from X-linked) |
| **Risk if Aa × aa** | 50% of offspring affected |
| **Risk if Aa × Aa** | 75% affected (but rare — would need both parents affected) |
| **Examples** | Huntington disease, Marfan syndrome, achondroplasia, familial hypercholesterolemia |

### Variable features:
- **Incomplete penetrance**: Genotype Aa but phenotypically normal → can skip generations
- **Variable expressivity**: Same genotype, different severity
- **Age-dependent penetrance**: Late onset (e.g., Huntington)

---

## Autosomal Recessive (AR)

| Feature | Detail |
|---------|--------|
| **Genotype of affected** | aa (homozygous) |
| **Key pattern** | Often skips generations (horizontal pattern in sibship) |
| **Parents of affected** | Both carriers (Aa) — usually unaffected |
| **Both sexes affected equally** | Yes |
| **Consanguinity** | Increases risk (both parents more likely to carry same rare allele) |
| **Risk if Aa × Aa** | 25% affected, 50% carrier, 25% unaffected non-carrier |
| **Carrier frequency** | Use Hardy-Weinberg: 2pq |
| **Examples** | Cystic fibrosis, sickle cell disease, PKU, Tay-Sachs, albinism |

### Carrier probability for unaffected sibling of affected:
- If parents are Aa × Aa, unaffected sibling has **2/3 chance of being a carrier** (not 1/2)
- Reasoning: Among unaffected offspring (AA or Aa), ratio is 1:2, so P(Aa) = 2/3

---

## X-Linked Recessive (XR)

| Feature | Detail |
|---------|--------|
| **Genotype of affected males** | Xᵃ Y (hemizygous) |
| **Genotype of carrier females** | Xᴬ Xᵃ (usually unaffected) |
| **Key pattern** | Mainly males affected; transmitted through carrier females |
| **No male-to-male transmission** | Father passes Y to sons, not X |
| **Affected father × carrier mother** | 50% sons affected, 50% daughters affected |
| **Carrier mother × unaffected father** | 50% sons affected, 50% daughters carriers |
| **Affected females** | Rare — require Xᵃ Xᵃ (affected father + carrier mother) |
| **Examples** | Hemophilia A & B, Duchenne muscular dystrophy, G6PD deficiency, red-green color blindness |

---

## X-Linked Dominant (XD)

| Feature | Detail |
|---------|--------|
| **Key pattern** | Affected father passes to ALL daughters, NO sons |
| **Both sexes affected** | Yes, but often more females |
| **Males may be more severely affected** | Sometimes lethal in males |
| **Risk from affected mother** | 50% of all children |
| **No male-to-male transmission** | Same as X-linked recessive |
| **Examples** | Rett syndrome, incontinentia pigmenti, Aicardi syndrome |

---

## Mitochondrial Inheritance

| Feature | Detail |
|---------|--------|
| **Inheritance** | Maternal only (mitochondria from egg) |
| **Key pattern** | Affected mother → all children can be affected |
| **Affected father** | Does NOT pass to children |
| **Heteroplasmy** | Variable expression due to mix of normal/mutant mtDNA |
| **Examples** | MELAS, MERRF, Leber hereditary optic neuropathy (LHON) |

---

## Bayesian Analysis for Carrier Risk

Use when prior probability must be updated with additional evidence (e.g., number of unaffected sons).

### Template:

| | Carrier (Aa) | Non-carrier (AA) |
|---|---|---|
| **Prior probability** | P₁ | P₂ |
| **Conditional probability** | P(evidence \| carrier) | P(evidence \| non-carrier) |
| **Joint probability** | Prior × Conditional | Prior × Conditional |
| **Posterior probability** | Joint / Sum of joints | Joint / Sum of joints |

### Example: Woman's brother has hemophilia. She has 3 unaffected sons. What's her carrier risk?

| | Carrier | Non-carrier |
|---|---|---|
| Prior | 1/2 | 1/2 |
| Conditional (3 unaffected sons) | (1/2)³ = 1/8 | 1 |
| Joint | 1/16 | 1/2 |
| **Posterior** | **(1/16) / (1/16 + 1/2) = 1/9** | **8/9** |

---

## Common Punnett Squares

### Aa × Aa (autosomal recessive cross)
```
        A       a
A      AA      Aa
a      Aa      aa
```
Ratio: 1 AA : 2 Aa : 1 aa → 3 unaffected : 1 affected

### Xᴬ Xᵃ × Xᴬ Y (carrier mother × normal father)
```
         Xᴬ       Y
Xᴬ     Xᴬ Xᴬ    Xᴬ Y
Xᵃ     Xᴬ Xᵃ    Xᵃ Y
```
Daughters: 50% carrier, 50% normal; Sons: 50% affected, 50% normal
