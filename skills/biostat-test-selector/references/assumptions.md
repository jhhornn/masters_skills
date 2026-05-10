# Statistical Test Assumptions Checklist

## How to Check Each Assumption

### 1. Normality
- **Visual**: Histogram, Q-Q plot
- **Formal tests**: Shapiro-Wilk (n < 50), Kolmogorov-Smirnov (n ≥ 50)
- **Rule of thumb**: With n > 30, t-tests and ANOVA are robust to mild non-normality (Central Limit Theorem)
- **R**: `shapiro.test(x)`, `qqnorm(x); qqline(x)`
- **SPSS**: Analyze → Descriptive Statistics → Explore → Plots → Normality plots with tests

### 2. Homogeneity of Variance (Homoscedasticity)
- **Visual**: Boxplots by group, residual plots
- **Formal test**: Levene's test (preferred), Bartlett's test (if data normal)
- **If violated**: Use Welch's t-test or Welch's ANOVA
- **R**: `leveneTest(y ~ group, data)` (from `car` package)
- **SPSS**: Included in t-test and ANOVA output automatically

### 3. Independence of Observations
- **Not testable statistically** — determined by study design
- **Violated when**: repeated measures, clustered data, matched pairs, time series
- **If violated**: Use paired/repeated measures tests or mixed models

### 4. Linearity (for regression/correlation)
- **Visual**: Scatterplot of X vs Y, residuals vs fitted values
- **If violated**: Transform variables (log, sqrt) or use non-linear models
- **R**: `plot(model)` — check residuals vs fitted

### 5. No Multicollinearity (multiple regression)
- **Check**: Variance Inflation Factor (VIF)
- **Threshold**: VIF > 5 is concerning, VIF > 10 is serious
- **R**: `vif(model)` from `car` package
- **Fix**: Remove one of the correlated predictors, or combine them

### 6. No Significant Outliers
- **Visual**: Boxplots, scatterplots
- **Formal**: Cook's distance (>1 is influential), leverage values
- **R**: `plot(model, which=4)` for Cook's distance

---

## Assumptions by Test

| Test | Key Assumptions |
|------|----------------|
| **Independent t-test** | Normality, homogeneity of variance, independence |
| **Paired t-test** | Normality of differences, independence of pairs |
| **One-way ANOVA** | Normality, homogeneity of variance, independence |
| **Repeated measures ANOVA** | Normality, sphericity (Mauchly's test) |
| **Chi-square** | Expected counts ≥ 5, independence |
| **Pearson correlation** | Both normal, linear relationship, no outliers |
| **Linear regression** | Linearity, normality of residuals, homoscedasticity, independence, no multicollinearity |
| **Logistic regression** | Linearity of logit, independence, no multicollinearity, adequate sample size |
| **Mann-Whitney U** | Independence, similar shape of distributions (for median comparison) |
| **Kruskal-Wallis** | Independence, similar shape of distributions |

---

## What to Do When Assumptions Are Violated

| Violated Assumption | Solution |
|---------------------|----------|
| Normality | Use non-parametric test OR transform data (log, sqrt, Box-Cox) |
| Homogeneity of variance | Use Welch's version of the test |
| Independence | Use repeated measures / paired / mixed models |
| Linearity | Transform variables or use non-linear model |
| Multicollinearity | Remove variable, combine, or use ridge regression |
| Outliers | Investigate, report with and without, use robust methods |
| Small expected counts (chi-sq) | Use Fisher's exact test |
| Sphericity (RM ANOVA) | Apply Greenhouse-Geisser or Huynh-Feldt correction |
