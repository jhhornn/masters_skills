# Regression Model Selection Guide

## Which Model for Which Outcome?

| Outcome Type | Model | Link Function | Coefficient Interpretation |
|---|---|---|---|
| **Continuous** (normal) | Linear regression | Identity | β = change in Y per unit change in X |
| **Binary** (0/1) | Logistic regression | Logit | exp(β) = Odds Ratio |
| **Binary** (common outcome) | Log-binomial or modified Poisson | Log | exp(β) = Risk Ratio |
| **Count** (0, 1, 2, ...) | Poisson regression | Log | exp(β) = Rate Ratio |
| **Count** (overdispersed) | Negative binomial regression | Log | exp(β) = Rate Ratio |
| **Ordinal** (ordered categories) | Ordinal logistic regression | Cumulative logit | exp(β) = cumulative OR |
| **Nominal** (3+ unordered) | Multinomial logistic regression | Generalized logit | exp(β) = OR vs reference |
| **Time-to-event** | Cox proportional hazards | — | exp(β) = Hazard Ratio |
| **Clustered/Repeated** | Mixed models (random effects) | Varies | Depends on outcome type |
| **Zero-inflated count** | Zero-inflated Poisson/NB | Log | Two components |

---

## Model Building Strategy

### 1. Purposeful Selection (Recommended for epi)
1. Run bivariate analysis for each potential predictor
2. Include variables with p < 0.20 in bivariate analysis
3. Fit full multivariable model
4. Remove non-significant variables one at a time (p > 0.05)
5. After each removal, check if remaining coefficients change by >10–20%
6. If yes → variable is a confounder → keep it regardless of p-value
7. Check for interactions (effect modification) with key predictors
8. Assess model fit

### 2. Pre-specified (Best practice for RCTs/confirmatory studies)
- Include variables specified in the analysis plan a priori
- Based on DAG (Directed Acyclic Graph) or prior knowledge
- Do NOT use data-driven selection

### 3. Stepwise (Use with caution)
- Forward, backward, or bidirectional
- Criticized: overfitting, unstable, ignores confounding
- Only acceptable for exploratory/prediction models, NOT causal inference

---

## Interpreting Coefficients

### Linear Regression
- **β**: For every 1-unit increase in X, Y changes by β units (adjusted for other variables)
- **95% CI for β**: If it includes 0, not significant
- **Continuous X**: β per unit of X
- **Binary X**: β = difference in mean Y between groups
- **R²**: Proportion of variance explained

### Logistic Regression
- **β**: Log-odds of outcome per unit increase in X
- **exp(β) = OR**: For every 1-unit increase in X, odds of outcome multiply by OR
- **95% CI for OR**: If it includes 1, not significant
- **Continuous X**: OR per unit — consider reporting per SD or clinically meaningful unit
- **Binary X**: OR = odds in exposed / odds in unexposed

**Reporting template**: "After adjusting for [confounders], [exposure] was associated with [OR] times the odds of [outcome] (95% CI: [lower]–[upper], p = [value])."

### Cox Regression
- **exp(β) = HR (Hazard Ratio)**: At any point in time, [exposure] group has HR times the hazard of [outcome] compared to reference
- **HR > 1**: Higher hazard (worse outcome if outcome is death/disease)
- **HR < 1**: Lower hazard (protective)
- **95% CI for HR**: If it includes 1, not significant

**Reporting template**: "After adjusting for [confounders], [exposure] was associated with a [HR] hazard of [outcome] (95% CI: [lower]–[upper], p = [value])."

### Poisson Regression
- **exp(β) = IRR (Incidence Rate Ratio)**: Rate in exposed is IRR times rate in unexposed
- **Offset**: Use log(person-time) as offset to account for varying follow-up

---

## Model Diagnostics

### Linear Regression
| Check | How | Problem |
|---|---|---|
| Linearity | Residuals vs fitted plot | Curved pattern |
| Normality of residuals | Q-Q plot, Shapiro-Wilk | Points off diagonal |
| Homoscedasticity | Residuals vs fitted | Fan/cone shape |
| Multicollinearity | VIF | VIF > 5 |
| Influential points | Cook's distance | Cook's D > 1 |

### Logistic Regression
| Check | How | Problem |
|---|---|---|
| Linearity of logit | Box-Tidwell test | Significant interaction with log(X) |
| Goodness of fit | Hosmer-Lemeshow test | p < 0.05 = poor fit |
| Discrimination | C-statistic (AUC) | < 0.7 = poor |
| Multicollinearity | VIF | VIF > 5 |
| Sample size | Events per variable | < 10 EPV = unstable |

### Cox Regression
| Check | How | Problem |
|---|---|---|
| Proportional hazards | Schoenfeld residuals, log-log plot | Non-parallel curves, significant test |
| Influential points | dfbeta plots | Large values |
| Linearity | Martingale residuals | Curved pattern |

---

## R Code Templates

### Linear Regression
```r
model <- lm(outcome ~ exposure + confounder1 + confounder2, data = df)
summary(model)
confint(model)
```

### Logistic Regression
```r
model <- glm(outcome ~ exposure + confounder1 + confounder2,
             family = binomial(link = "logit"), data = df)
exp(cbind(OR = coef(model), confint(model)))  # ORs with CIs
```

### Cox Regression
```r
library(survival)
model <- coxph(Surv(time, event) ~ exposure + confounder1 + confounder2, data = df)
summary(model)  # HRs with CIs
cox.zph(model)  # PH assumption test
```

### Poisson Regression
```r
model <- glm(count ~ exposure + confounder1 + offset(log(person_time)),
             family = poisson(link = "log"), data = df)
exp(cbind(IRR = coef(model), confint(model)))
```
