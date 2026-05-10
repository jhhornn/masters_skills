# Epidemiological Formulas

## Standard 2×2 Table Layout

```
                  Disease+    Disease-    Total
Exposed+             a           b        a+b
Exposed-             c           d        c+d
Total               a+c         b+d        N
```

---

## Measures of Disease Frequency

| Measure | Formula | Units | Notes |
|---------|---------|-------|-------|
| **Prevalence** | Existing cases / Population at a point in time | Proportion (0–1) or per 1,000 | Snapshot; no time dimension |
| **Period Prevalence** | Cases during period / Mid-period population | Proportion | Includes existing + new cases |
| **Cumulative Incidence (Risk)** | New cases / Population at risk at start | Proportion (0–1) | Requires defined time period; everyone followed for same duration |
| **Incidence Rate (IR)** | New cases / Person-time at risk | Per person-years | Accounts for varying follow-up times |
| **Attack Rate** | Cases / Population at risk during outbreak | Proportion | Special CI for outbreaks |
| **Mortality Rate** | Deaths / Mid-period population | Per 100,000/year | Crude or cause-specific |
| **Case Fatality Rate (CFR)** | Deaths from disease / Cases of disease | Proportion (%) | Severity measure, not a true rate |

### Relationship
- Prevalence ≈ Incidence × Duration (when prevalence is low and disease is in steady state)

---

## Measures of Association

### Relative Measures (Ratio)

| Measure | Formula | Interpretation |
|---------|---------|---------------|
| **Risk Ratio (RR)** | [a/(a+b)] / [c/(c+d)] | How many times more likely exposed are to get disease vs unexposed |
| **Rate Ratio** | IR_exposed / IR_unexposed | Same as RR but using incidence rates |
| **Odds Ratio (OR)** | (a×d) / (b×c) | Ratio of odds of exposure in cases vs controls |
| **Prevalence Ratio** | Prev_exposed / Prev_unexposed | For cross-sectional studies |

### Interpretation of RR / OR

| Value | Meaning |
|-------|---------|
| = 1 | No association |
| > 1 | Positive association (exposure increases risk) |
| < 1 | Negative association (exposure is protective) |

**When OR ≈ RR**: When outcome is rare (<10%) — the rare disease assumption.

### Absolute Measures (Difference)

| Measure | Formula | Interpretation |
|---------|---------|---------------|
| **Attributable Risk (AR)** / Risk Difference | [a/(a+b)] − [c/(c+d)] | Excess risk due to exposure |
| **Attributable Risk Percent (AR%)** | AR / [a/(a+b)] × 100 | % of risk in exposed attributable to exposure |
| **Population Attributable Risk (PAR)** | Incidence_total − Incidence_unexposed | Excess risk in population due to exposure |
| **PAR%** | PAR / Incidence_total × 100 | % of disease in population attributable to exposure |
| **NNT (Number Needed to Treat)** | 1 / AR (absolute risk reduction) | Number to treat to prevent one case |
| **NNH (Number Needed to Harm)** | 1 / AR (absolute risk increase) | Number exposed for one additional case |

### PAR% Alternative Formula (Levin's formula)
$$PAR\% = \frac{P_e(RR - 1)}{P_e(RR - 1) + 1} \times 100$$

Where $P_e$ = prevalence of exposure in the population.

---

## Screening Test Metrics

### 2×2 Table for Screening

```
                  Disease+    Disease-
Test+               TP          FP        TP+FP
Test-               FN          TN        FN+TN
                  TP+FN       FP+TN        N
```

| Measure | Formula | Question Answered |
|---------|---------|-------------------|
| **Sensitivity** | TP / (TP+FN) | Of those WITH disease, how many test positive? |
| **Specificity** | TN / (FP+TN) | Of those WITHOUT disease, how many test negative? |
| **PPV** | TP / (TP+FP) | Of those who test positive, how many have disease? |
| **NPV** | TN / (FN+TN) | Of those who test negative, how many are disease-free? |
| **Accuracy** | (TP+TN) / N | Overall proportion correctly classified |
| **LR+** | Sensitivity / (1−Specificity) | How much a positive test increases disease probability |
| **LR−** | (1−Sensitivity) / Specificity | How much a negative test decreases disease probability |

### PPV depends on prevalence:
$$PPV = \frac{Sensitivity \times Prevalence}{Sensitivity \times Prevalence + (1-Specificity)(1-Prevalence)}$$

**Key insight**: Even a very specific test has low PPV in low-prevalence populations.

---

## Which Measure for Which Design?

| Study Design | Can Calculate | Cannot Calculate |
|---|---|---|
| **RCT** | RR, AR, NNT, incidence | — |
| **Cohort** | RR, AR, PAR, incidence, NNT | — |
| **Case-Control** | OR only | RR, AR, incidence (no denominator) |
| **Cross-Sectional** | Prevalence ratio, prevalence OR | Incidence, true RR |

---

## Confidence Intervals

### 95% CI for OR (Woolf method)
$$\ln(OR) \pm 1.96 \times \sqrt{\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d}}$$

Then exponentiate both bounds.

### 95% CI for RR
$$\ln(RR) \pm 1.96 \times \sqrt{\frac{1}{a} - \frac{1}{a+b} + \frac{1}{c} - \frac{1}{c+d}}$$

Then exponentiate both bounds.

**If 95% CI includes 1** → not statistically significant at α = 0.05.
