# Statistical Test Decision Tree

## Step 1: What is your research goal?

```
What are you trying to do?
├── COMPARE groups (differences)          → Go to Step 2
├── ASSOCIATE two variables (correlation) → Go to Step 3
├── PREDICT an outcome (regression)       → Go to Step 4
└── TIME-TO-EVENT (survival)              → Go to Step 5
```

---

## Step 2: Comparing Groups

### What is the outcome variable type?

#### Continuous Outcome
```
How many groups?
├── 1 group (vs known value)
│   ├── Normal → One-sample t-test
│   └── Not normal → Wilcoxon signed-rank test
├── 2 groups
│   ├── Independent
│   │   ├── Normal + equal variance → Independent t-test
│   │   ├── Normal + unequal variance → Welch's t-test
│   │   └── Not normal → Mann-Whitney U test
│   └── Paired/Matched
│       ├── Normal → Paired t-test
│       └── Not normal → Wilcoxon signed-rank test
└── 3+ groups
    ├── Independent
    │   ├── Normal + equal variance → One-way ANOVA (+ post-hoc: Tukey, Bonferroni)
    │   ├── Normal + unequal variance → Welch's ANOVA
    │   └── Not normal → Kruskal-Wallis (+ post-hoc: Dunn's test)
    └── Repeated measures / Matched
        ├── Normal → Repeated measures ANOVA
        └── Not normal → Friedman test
```

#### Categorical / Binary Outcome
```
How many groups?
├── 2 groups
│   ├── Expected cell counts ≥ 5 → Chi-square test of independence
│   └── Any expected count < 5 → Fisher's exact test
└── 3+ groups
    ├── Expected counts ≥ 5 → Chi-square test
    └── Small counts → Fisher's exact or Fisher-Freeman-Halton
```

#### Ordinal Outcome
```
├── 2 groups → Mann-Whitney U
└── 3+ groups → Kruskal-Wallis
```

---

## Step 3: Association (Correlation)

```
What types of variables?
├── Both continuous
│   ├── Both normal, linear relationship → Pearson's r
│   └── Non-normal or ordinal → Spearman's ρ (rho)
├── Both ordinal → Spearman's ρ or Kendall's τ (tau)
└── One continuous, one categorical → Point-biserial correlation (= Pearson's r)
```

---

## Step 4: Prediction (Regression)

```
What is the outcome variable?
├── Continuous → Linear regression
│   ├── 1 predictor → Simple linear regression
│   └── 2+ predictors → Multiple linear regression
├── Binary (0/1) → Logistic regression
│   ├── 1 predictor → Simple logistic regression
│   └── 2+ predictors → Multiple logistic regression
├── Ordinal (ordered categories) → Ordinal logistic regression
├── Count data (0, 1, 2, ...) → Poisson regression
│   └── Overdispersed → Negative binomial regression
├── Multinomial (3+ unordered categories) → Multinomial logistic regression
└── Time-to-event → Cox proportional hazards (see Step 5)
```

---

## Step 5: Survival / Time-to-Event Analysis

```
├── Describe survival curves → Kaplan-Meier
├── Compare 2+ survival curves → Log-rank test
├── Adjust for covariates → Cox proportional hazards regression
└── Competing risks → Fine-Gray model
```

---

## Quick Reference Table

| Outcome | Groups | Independent | Normal | Test |
|---------|--------|-------------|--------|------|
| Continuous | 2 | Yes | Yes | Independent t-test |
| Continuous | 2 | Yes | No | Mann-Whitney U |
| Continuous | 2 | No (paired) | Yes | Paired t-test |
| Continuous | 2 | No (paired) | No | Wilcoxon signed-rank |
| Continuous | 3+ | Yes | Yes | One-way ANOVA |
| Continuous | 3+ | Yes | No | Kruskal-Wallis |
| Continuous | 3+ | No (repeated) | Yes | Repeated measures ANOVA |
| Continuous | 3+ | No (repeated) | No | Friedman test |
| Binary | 2 | Yes | — | Chi-square / Fisher's |
| Binary | 2 | No (matched) | — | McNemar's test |
| Ordinal | 2 | Yes | — | Mann-Whitney U |
| Time-to-event | 2+ | Yes | — | Log-rank test |
| Continuous | — | Prediction | Yes | Linear regression |
| Binary | — | Prediction | — | Logistic regression |
| Count | — | Prediction | — | Poisson regression |
