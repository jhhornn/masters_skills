---
name: biostat-regression
description: 'Select, build, and interpret regression models for health research. Use when: linear regression, logistic regression, Cox regression, Poisson regression, model selection, multivariate analysis. Triggers: "regression", "logistic", "linear model", "Cox regression", "survival analysis", "predictors", "adjusted analysis", "multivariable", "confounders in model".'
---

# Regression Model Selection & Interpretation

## When to Use
- You need to choose between regression model types
- You have a multivariable analysis to plan
- You need to interpret regression output (coefficients, OR, HR)
- You need to assess model fit and diagnostics
- You need to decide which confounders to include

## Procedure
1. Ask the user for:
   - **Outcome variable**: type (continuous, binary, count, time-to-event, ordinal)
   - **Predictors**: exposure of interest + potential confounders
   - **Sample size**: n and number of events (if binary/survival)
   - **Software**: R, SPSS, or Stata
2. Select model type from [model selection guide](./references/model-selection.md)
3. Advise on variable selection strategy (purposeful, stepwise, or pre-specified)
4. Provide code to fit the model
5. Guide interpretation of output (coefficients → OR/HR, CIs, p-values)
6. Advise on model diagnostics

## Output Format
- **Recommended Model**: Type and justification
- **Model Equation**: Written out
- **Variable Selection**: Which confounders to include and why
- **Code**: In user's software
- **Interpretation Template**: How to report each coefficient
- **Diagnostics**: What to check and how
