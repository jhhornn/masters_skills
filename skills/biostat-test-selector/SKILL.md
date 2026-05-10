---
name: biostat-test-selector
description: 'Select the correct statistical test for a research question and dataset. Use when: choosing between t-test, chi-square, ANOVA, Mann-Whitney, regression, survival analysis. Triggers: "which test", "what analysis", "statistical test for", "compare groups", "parametric vs non-parametric", "what test should I use", "choose a test".'
---

# Statistical Test Selector

## When to Use
- You have data and need to choose the right statistical test
- You're unsure whether to use parametric vs non-parametric
- You need to justify your choice of analysis in a methods section
- You want to verify your planned analysis is appropriate

## Procedure
1. Ask the user for:
   - **Outcome variable type**: continuous, binary, categorical, ordinal, time-to-event
   - **Number of groups**: 1, 2, or 3+
   - **Independent or paired/matched**: are observations independent?
   - **Sample size**: approximate n per group
   - **Research question**: difference, association, prediction, or survival
2. Check assumptions using [assumptions checklist](./references/assumptions.md)
3. Walk through the [decision tree](./references/decision-tree.md)
4. Recommend the test with justification
5. Provide the R and/or SPSS syntax to run it

## Output Format
- **Recommended Test**: Name and one-line rationale
- **Assumptions to Verify**: Bulleted list with how to check each
- **Non-parametric Alternative**: In case assumptions are violated
- **Code**: In R (default), SPSS, or Stata — ask user preference if unknown
- **How to Interpret**: What to look for in the output (test statistic, p-value, effect size)
- **How to Report**: APA-style reporting template
