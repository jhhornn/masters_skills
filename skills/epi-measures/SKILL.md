---
name: epi-measures
description: 'Calculate and interpret epidemiological measures of disease frequency and association. Use when: calculating odds ratio, relative risk, attributable risk, NNT, incidence, prevalence, sensitivity, specificity. Triggers: "odds ratio", "relative risk", "2x2 table", "NNT", "number needed to treat", "incidence rate", "prevalence", "attributable risk", "PAR", "sensitivity specificity", "calculate OR", "calculate RR".'
---

# Epidemiological Measures Calculator

## When to Use
- You have a 2×2 table and need to calculate measures of association
- You need to calculate disease frequency (incidence, prevalence)
- You need to interpret OR, RR, or AR in context
- You need screening test metrics (sensitivity, specificity, PPV, NPV)
- You need to calculate NNT or NNH for clinical decision-making

## Procedure

### For 2×2 table calculations:
1. Ask the user for their 2×2 table data (or raw numbers)
2. Set up the table in standard format:

```
              Disease+    Disease-
Exposed+         a           b        a+b
Exposed-         c           d        c+d
                a+c         b+d        N
```

3. Calculate all relevant measures using [formulas reference](./references/formulas.md)
4. Interpret each measure in plain language
5. Note which measures are appropriate for the study design

### For incidence/prevalence:
1. Ask for numerator, denominator, and time period
2. Calculate using appropriate formula
3. Specify units (per 1,000; per 100,000; person-years)

### For screening metrics:
1. Set up the 2×2 table (test result vs true disease status)
2. Calculate sensitivity, specificity, PPV, NPV, accuracy
3. Discuss the trade-off between sensitivity and specificity

## Output Format
- **2×2 Table**: Displayed with marginal totals
- **Measures**: Each with formula, calculation, result, and interpretation
- **Study Design Note**: Which measures are valid for this design
- **Clinical Interpretation**: What the numbers mean in practice
