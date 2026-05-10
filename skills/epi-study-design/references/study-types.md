# Epidemiological Study Types

## Hierarchy of Evidence (Strongest → Weakest for Causation)
1. Systematic Review / Meta-Analysis
2. Randomized Controlled Trial (RCT)
3. Cohort Study (prospective > retrospective)
4. Case-Control Study
5. Cross-Sectional Study
6. Ecological Study
7. Case Report / Case Series

---

## Randomized Controlled Trial (RCT)

| Feature | Detail |
|---------|--------|
| **Direction** | Exposure → Outcome (prospective) |
| **Measure** | Risk, Risk Ratio, Risk Difference |
| **Best for** | Testing interventions, establishing causation |
| **Strengths** | Randomization controls confounding; strongest causal evidence |
| **Weaknesses** | Expensive, time-consuming, ethical constraints, volunteer bias |
| **Key biases** | Selection bias (if randomization fails), attrition bias, Hawthorne effect |
| **Cannot use when** | Unethical to assign exposure (e.g., smoking), rare outcomes |

## Cohort Study

| Feature | Detail |
|---------|--------|
| **Direction** | Exposure → Outcome |
| **Subtypes** | Prospective (follow forward), Retrospective (use existing records) |
| **Measure** | Incidence, Risk Ratio (RR), Rate Ratio, Attributable Risk |
| **Best for** | Multiple outcomes from one exposure, rare exposures, incidence |
| **Strengths** | Temporal sequence established, can calculate incidence, multiple outcomes |
| **Weaknesses** | Expensive (prospective), loss to follow-up, time-consuming |
| **Key biases** | Selection bias, loss to follow-up, information bias |
| **Cannot use when** | Rare outcomes (need huge sample), limited time/budget |

## Case-Control Study

| Feature | Detail |
|---------|--------|
| **Direction** | Outcome → Exposure (retrospective) |
| **Measure** | Odds Ratio (OR) — approximates RR when outcome is rare (<10%) |
| **Best for** | Rare diseases, multiple exposures, outbreaks |
| **Strengths** | Fast, cheap, good for rare outcomes, multiple exposures |
| **Weaknesses** | Cannot calculate incidence/prevalence, recall bias, selection of controls is critical |
| **Key biases** | Recall bias, selection bias (control selection), interviewer bias |
| **Variants** | Nested case-control (within a cohort), case-cohort |

## Cross-Sectional Study

| Feature | Detail |
|---------|--------|
| **Direction** | Exposure and outcome measured simultaneously |
| **Measure** | Prevalence, Prevalence Ratio, Prevalence Odds Ratio |
| **Best for** | Burden of disease, health service planning, generating hypotheses |
| **Strengths** | Fast, cheap, good for prevalence estimation |
| **Weaknesses** | No temporal sequence (chicken-or-egg), prevalence-incidence bias |
| **Key biases** | Prevalence-incidence bias (Neyman bias), non-response bias |
| **Cannot use when** | Need to establish causation, rare diseases |

## Ecological Study

| Feature | Detail |
|---------|--------|
| **Direction** | Group-level exposure and outcome |
| **Measure** | Correlation at population level |
| **Best for** | Generating hypotheses, policy comparisons across regions |
| **Strengths** | Uses readily available data, cheap, can study population-level exposures |
| **Weaknesses** | Ecological fallacy (group ≠ individual), confounding |
| **Key biases** | Ecological fallacy, aggregation bias |

---

## Quick Decision Guide

```
Is the goal to test an intervention?
├── YES → Can you ethically randomize?
│   ├── YES → RCT
│   └── NO → Quasi-experimental / Cohort
└── NO → Is the outcome rare?
    ├── YES → Case-Control
    └── NO → Is the exposure rare?
        ├── YES → Cohort
        └── NO → Need incidence or just prevalence?
            ├── Incidence → Cohort
            └── Prevalence → Cross-Sectional
```
