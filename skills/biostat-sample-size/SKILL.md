---
name: biostat-sample-size
description: 'Calculate required sample size and statistical power for study designs. Use when: planning a study, power analysis, determining how many participants needed. Triggers: "sample size", "power analysis", "how many subjects", "power calculation", "sample size formula", "n needed".'
---

# Sample Size & Power Calculator

## When to Use
- Planning a new study and need to determine required sample size
- Performing a power analysis for a grant proposal or protocol
- Determining if a completed study was adequately powered (post-hoc)
- Justifying sample size in a methods section

## Procedure
1. Ask the user for:
   - **Study design**: RCT, cohort, case-control, cross-sectional, survey
   - **Primary outcome**: what is being measured
   - **Type of comparison**: means, proportions, correlation, survival
   - **Significance level (α)**: usually 0.05
   - **Power (1−β)**: usually 0.80 or 0.90
   - **Expected effect size** or clinically meaningful difference
   - **Variability** (SD for continuous outcomes, expected proportions for binary)
2. Select the appropriate formula from [formulas reference](./references/formulas.md)
3. Calculate the sample size step by step (show work)
4. Adjust for:
   - Expected dropout/loss to follow-up (inflate by 1/(1−dropout rate))
   - Unequal group sizes if applicable
   - Clustering if cluster-randomized
5. Provide the R code to verify the calculation

## Output Format
- **Required n per group**: The number
- **Total N**: Including all groups
- **Adjusted N**: After accounting for dropout
- **Formula used**: Written out with values substituted
- **Assumptions**: Listed explicitly
- **R code**: Using `pwr` package to verify
- **Sensitivity note**: What happens if effect size is smaller than expected
