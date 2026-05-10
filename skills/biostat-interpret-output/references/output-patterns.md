# Statistical Output Interpretation Patterns

## How to Read Common Outputs

---

## 1. Independent t-test

### Key numbers to extract:
- **t-statistic**: The test statistic
- **df**: Degrees of freedom (n₁ + n₂ − 2)
- **p-value**: Significance
- **Mean difference**: And its 95% CI
- **Group means and SDs**: For descriptive reporting

### R output pattern:
```
Welch Two Sample t-test

t = 2.45, df = 48.3, p-value = 0.018
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
  0.52  5.48
sample estimates:
mean of x  mean of y
   12.5       9.5
```

### How to report:
"There was a statistically significant difference in [outcome] between [group1] (M = 12.5, SD = X) and [group2] (M = 9.5, SD = X); t(48.3) = 2.45, p = 0.018, 95% CI [0.52, 5.48]."

---

## 2. One-way ANOVA

### Key numbers:
- **F-statistic**: Between-group variance / within-group variance
- **df**: (k−1, N−k) where k = number of groups
- **p-value**: Overall test
- **Post-hoc results**: Which specific groups differ

### R output pattern:
```
            Df  Sum Sq  Mean Sq  F value  Pr(>F)
group        2   150.3    75.1    8.42    0.001 **
Residuals   57   508.2     8.9
```

### How to report:
"There was a statistically significant difference in [outcome] across groups, F(2, 57) = 8.42, p = 0.001. Post-hoc comparisons using Tukey's HSD indicated that [group1] was significantly different from [group2] (p = X)."

---

## 3. Chi-Square Test

### Key numbers:
- **χ² statistic**: Test statistic
- **df**: (rows−1)(cols−1)
- **p-value**: Significance
- **Expected counts**: Check all ≥ 5
- **Observed vs Expected**: Where the differences are

### How to report:
"There was a statistically significant association between [var1] and [var2], χ²(1, N = 200) = 6.84, p = 0.009."

---

## 4. Logistic Regression

### Key numbers per predictor:
- **Estimate (β)**: Log-odds coefficient
- **Std. Error**: Standard error of β
- **z value** (or Wald statistic): β / SE
- **Pr(>|z|)**: p-value
- **exp(β) = OR**: The odds ratio
- **95% CI for OR**: Confidence interval

### R output pattern:
```
Coefficients:
             Estimate Std. Error z value Pr(>|z|)
(Intercept)   -2.310    0.456   -5.066   <0.001 ***
smoking        1.204    0.312    3.859    0.0001 ***
age            0.045    0.015    3.000    0.003  **
```

### Interpretation:
- **smoking**: exp(1.204) = 3.33 → Smokers have 3.33 times the odds of [outcome] compared to non-smokers, adjusted for age
- **age**: exp(0.045) = 1.046 → Each year of age increases odds by 4.6%

### How to report:
"After adjusting for age, smoking was significantly associated with [outcome] (OR = 3.33, 95% CI: 1.81–6.14, p < 0.001)."

---

## 5. Linear Regression

### Key numbers:
- **Coefficients (β)**: Change in Y per unit X
- **R²**: Proportion of variance explained
- **Adjusted R²**: Penalized for number of predictors
- **F-statistic**: Overall model significance
- **Residual standard error**: Typical prediction error

### R output pattern:
```
Coefficients:
            Estimate Std. Error t value Pr(>|t|)
(Intercept)  15.200    2.100    7.238   <0.001 ***
bmi           0.350    0.080    4.375    <0.001 ***
age           0.120    0.030    4.000    <0.001 ***

Residual standard error: 4.2 on 97 degrees of freedom
Multiple R-squared: 0.312, Adjusted R-squared: 0.298
F-statistic: 22.05 on 2 and 97 DF, p-value: < 0.001
```

### How to report:
"BMI was significantly associated with [outcome] (β = 0.35, 95% CI: 0.19–0.51, p < 0.001), indicating that each 1 kg/m² increase in BMI was associated with a 0.35-unit increase in [outcome], after adjusting for age. The model explained 29.8% of the variance (adjusted R² = 0.298)."

---

## 6. Cox Proportional Hazards

### Key numbers:
- **coef (β)**: Log hazard ratio
- **exp(coef) = HR**: Hazard ratio
- **se(coef)**: Standard error
- **z**: Wald statistic
- **p**: p-value
- **Concordance (C-index)**: Model discrimination (like AUC)
- **Likelihood ratio test**: Overall model significance

### R output pattern:
```
            coef  exp(coef)  se(coef)    z      p
treatment  -0.693   0.500     0.200   -3.465  0.001
age         0.030   1.031     0.010    3.000  0.003

Concordance = 0.72
Likelihood ratio test = 18.5, p = 0.0001
```

### How to report:
"Treatment was associated with a 50% reduction in the hazard of [event] (HR = 0.50, 95% CI: 0.34–0.74, p = 0.001), after adjusting for age."

---

## 7. Kaplan-Meier / Log-rank Test

### Key numbers:
- **Median survival time**: Per group (with 95% CI)
- **Log-rank χ²**: Test statistic
- **p-value**: From log-rank test
- **Survival probabilities at specific times**: e.g., 1-year, 5-year survival

### How to report:
"Median survival was 24 months (95% CI: 18–30) in the treatment group and 15 months (95% CI: 11–20) in the control group. The difference was statistically significant (log-rank χ² = 8.5, p = 0.004)."

---

## Common Red Flags in Output

| Flag | What It Means |
|------|---------------|
| Very large coefficient or SE | Separation, multicollinearity, or model instability |
| Warning: "fitted probabilities 0 or 1" | Perfect/quasi-perfect separation in logistic regression |
| Negative R² (adjusted) | Model is worse than the mean |
| VIF > 5 | Multicollinearity present |
| Hosmer-Lemeshow p < 0.05 | Poor model fit (logistic) |
| Schoenfeld residuals p < 0.05 | PH assumption violated (Cox) |
| Expected count < 5 | Chi-square may be unreliable |
| Residual deviance >> df | Overdispersion (Poisson) |
