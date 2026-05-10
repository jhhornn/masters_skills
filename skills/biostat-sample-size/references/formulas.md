# Sample Size Formulas

## Key Parameters

| Symbol | Meaning | Common Values |
|--------|---------|---------------|
| α | Significance level (Type I error) | 0.05, 0.01 |
| β | Type II error | 0.20, 0.10 |
| 1−β | Power | 0.80, 0.90 |
| $Z_α$ | Z-value for α (two-sided) | 1.96 (α=0.05), 2.576 (α=0.01) |
| $Z_β$ | Z-value for β | 0.842 (power=0.80), 1.282 (power=0.90) |
| δ | Minimum detectable difference | Study-specific |
| σ | Standard deviation | From pilot data or literature |

---

## 1. Comparing Two Means (Independent t-test)

$$n = \frac{2(Z_{\alpha/2} + Z_\beta)^2 \sigma^2}{\delta^2}$$

Where:
- $n$ = sample size per group
- $\sigma$ = pooled standard deviation
- $\delta$ = minimum detectable difference between means

**R code**:
```r
library(pwr)
pwr.t.test(d = delta/sigma, sig.level = 0.05, power = 0.80, type = "two.sample")
```

## 2. Comparing Two Proportions (Chi-square / Z-test)

$$n = \frac{[Z_{\alpha/2}\sqrt{2\bar{p}(1-\bar{p})} + Z_\beta\sqrt{p_1(1-p_1) + p_2(1-p_2)}]^2}{(p_1 - p_2)^2}$$

Where:
- $p_1, p_2$ = expected proportions in each group
- $\bar{p} = (p_1 + p_2) / 2$

**R code**:
```r
library(pwr)
h <- 2 * asin(sqrt(p1)) - 2 * asin(sqrt(p2))  # Cohen's h
pwr.2p.test(h = h, sig.level = 0.05, power = 0.80)
```

## 3. One-sample Mean vs Known Value

$$n = \frac{(Z_{\alpha/2} + Z_\beta)^2 \sigma^2}{\delta^2}$$

## 4. Paired t-test

$$n = \frac{(Z_{\alpha/2} + Z_\beta)^2 \sigma_d^2}{\delta^2}$$

Where $\sigma_d$ = standard deviation of the paired differences.

## 5. Correlation

$$n = \left(\frac{Z_{\alpha/2} + Z_\beta}{C(r)}\right)^2 + 3$$

Where $C(r) = 0.5 \ln\frac{1+r}{1-r}$ (Fisher's Z transformation of expected r).

**R code**:
```r
library(pwr)
pwr.r.test(r = 0.3, sig.level = 0.05, power = 0.80)
```

## 6. One-way ANOVA (k groups)

$$n = \frac{(Z_{\alpha/2} + Z_\beta)^2 \times k \times \sigma^2}{\sum(\mu_i - \bar{\mu})^2}$$

**R code** (using Cohen's f):
```r
library(pwr)
pwr.anova.test(k = 3, f = 0.25, sig.level = 0.05, power = 0.80)
```

## 7. Logistic Regression

Rule of thumb: **10 events per variable (EPV)**

$$n = \frac{10 \times p}{P(\text{event})}$$

Where $p$ = number of predictors, $P(\text{event})$ = proportion with outcome.

More precise: use simulation or the formula by Hsieh (1989).

## 8. Case-Control Study

$$n_{cases} = \frac{(Z_{\alpha/2} + Z_\beta)^2 \bar{p}(1-\bar{p})(r+1)}{r(p_1 - p_2)^2}$$

Where:
- $r$ = ratio of controls to cases
- $p_1$ = proportion exposed among cases
- $p_2$ = proportion exposed among controls
- $\bar{p} = (p_1 + rp_2) / (r + 1)$

## 9. Survey / Prevalence Study

$$n = \frac{Z_{\alpha/2}^2 \times p(1-p)}{d^2}$$

Where:
- $p$ = expected prevalence
- $d$ = desired margin of error (precision)

For finite population: $n_{adj} = \frac{n}{1 + (n-1)/N}$

---

## Cohen's Conventions for Effect Size

| Test | Small | Medium | Large |
|------|-------|--------|-------|
| t-test (Cohen's d) | 0.2 | 0.5 | 0.8 |
| ANOVA (Cohen's f) | 0.10 | 0.25 | 0.40 |
| Chi-square (Cohen's w) | 0.10 | 0.30 | 0.50 |
| Correlation (r) | 0.10 | 0.30 | 0.50 |
| Odds Ratio | 1.5 | 2.5 | 4.0 |

**Warning**: Always prefer effect sizes from literature or pilot data over Cohen's conventions.

---

## Adjustments

### Dropout adjustment
$$n_{adjusted} = \frac{n}{1 - \text{dropout rate}}$$

### Unequal group sizes (ratio k:1)
$$n_1 = n \times \frac{(k+1)}{2k}, \quad n_2 = k \times n_1$$

### Design effect (cluster RCT)
$$n_{cluster} = n \times [1 + (m-1) \times ICC]$$

Where $m$ = cluster size, $ICC$ = intraclass correlation coefficient.
