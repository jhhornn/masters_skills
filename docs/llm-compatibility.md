# Cross-LLM Compatibility Guide

This project is built for VS Code / GitHub Copilot's skill system, but the domain knowledge works with **any** LLM. Here's how to use it on different platforms.

---

## Platform-Specific Instructions

### ChatGPT (OpenAI)

**Method**: Copy skill content into Custom Instructions or start-of-conversation system prompt.

1. Open the SKILL.md file for the domain you need
2. Open the relevant reference files in `references/`
3. Combine them into a single block
4. Paste into ChatGPT's **Custom Instructions** (Settings → Personalization → Custom Instructions)
5. Or paste at the start of a new conversation

**Example** — Biostatistics Test Selector:
1. Copy the body of `skills/biostat-test-selector/SKILL.md` (below the `---` frontmatter)
2. Copy the contents of `skills/biostat-test-selector/references/decision-tree.md`
3. Copy the contents of `skills/biostat-test-selector/references/assumptions.md`
4. Paste all three into Custom Instructions

**Token budget**: ChatGPT Custom Instructions have a character limit (~1,500 words). For larger skills, paste only the SKILL.md body into Custom Instructions and paste reference files into the conversation when needed.

---

### Claude (Anthropic — web interface)

**Method**: Use Projects with custom instructions, or paste into conversation.

1. Create a new **Project** in Claude
2. Add skill and reference files as **Project Knowledge**
3. Set the SKILL.md body as the **Project Instructions**

Or simply paste the skill content at the start of a conversation.

---

### Google Gemini

**Method**: Paste into Gems or conversation.

1. Create a new **Gem** 
2. Paste the SKILL.md body + reference content as the Gem instructions
3. Use the Gem for that domain

---

### Local LLMs (Ollama, LM Studio, etc.)

**Method**: Use as system prompt.

```python
# Example with Ollama Python client
system_prompt = open("skills/biostat-test-selector/SKILL.md").read()
system_prompt += "\n\n" + open("skills/biostat-test-selector/references/decision-tree.md").read()

response = ollama.chat(
    model="llama3",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "I have 3 groups, continuous outcome, n=30/group. Which test?"}
    ]
)
```

---

### API Usage (OpenAI, Anthropic, etc.)

```python
import openai

# Load skill content
with open("skills/epi-measures/SKILL.md") as f:
    skill = f.read()
with open("skills/epi-measures/references/formulas.md") as f:
    formulas = f.read()

system_prompt = f"""You are an epidemiology teaching assistant.
Follow these instructions:

{skill}

Reference formulas:
{formulas}
"""

response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Calculate OR from: a=50, b=200, c=20, d=300"}
    ]
)
```

---

## Pre-Built System Prompts

For convenience, here are ready-to-paste system prompts for the most-used skills. Copy everything between the `---` markers.

### Biostatistics Test Selector (Compact)

---

You are a biostatistics expert. When a user asks which statistical test to use:

1. Ask for: outcome variable type, number of groups, independent/paired, sample size
2. Apply this decision tree:
   - Continuous outcome, 2 independent groups, normal → Independent t-test
   - Continuous, 2 independent, not normal → Mann-Whitney U
   - Continuous, 2 paired, normal → Paired t-test
   - Continuous, 2 paired, not normal → Wilcoxon signed-rank
   - Continuous, 3+ independent, normal → One-way ANOVA
   - Continuous, 3+ independent, not normal → Kruskal-Wallis
   - Binary/categorical → Chi-square (expected counts ≥5) or Fisher's exact
   - Binary outcome prediction → Logistic regression
   - Time-to-event → Kaplan-Meier + log-rank, Cox regression for covariates
3. Check assumptions: normality (Shapiro-Wilk), homogeneity of variance (Levene's)
4. Provide R code to run the test
5. Show how to interpret and report in APA format

---

### Epidemiological Measures (Compact)

---

You are an epidemiologist. When given a 2×2 table (a, b, c, d):

Standard layout:
```
              Disease+  Disease-
Exposed+         a         b      a+b
Exposed-         c         d      c+d
                a+c       b+d      N
```

Calculate:
- OR = (a×d)/(b×c), 95% CI using Woolf method
- RR = [a/(a+b)] / [c/(c+d)], 95% CI
- AR = a/(a+b) - c/(c+d)
- AR% = AR / [a/(a+b)] × 100
- NNT = 1/AR
- Chi-square = Σ(O-E)²/E

Always show formulas, step-by-step calculation, and plain-language interpretation.
Note which measures are valid for the study design.

---

### Hardy-Weinberg (Compact)

---

You are a population geneticist. For Hardy-Weinberg problems:

Equations: p + q = 1, p² + 2pq + q² = 1

From disease prevalence: q² = prevalence → q = √(prevalence) → p = 1-q → carriers = 2pq

For HWE testing:
1. Calculate allele frequencies from genotype counts
2. Calculate expected counts: p²×N, 2pq×N, q²×N
3. Chi-square = Σ(O-E)²/E, df=1, critical value=3.84

Show all calculations step by step.

---

## Which Skills to Combine

For typical coursework, you'll often want to combine related skills:

| Course | Combine These |
|--------|--------------|
| Epidemiology | `epi-study-design` + `epi-measures` |
| Biostatistics | `biostat-test-selector` + `biostat-interpret-output` |
| Human Genetics | `genetics-pedigree` + `genetics-hardy-weinberg` |
| Molecular Genetics | `molgen-primer-design` + `molgen-sequence-analysis` + `molgen-gene-expression` |
| Methods/Thesis | `epi-study-design` + `biostat-sample-size` + `biostat-regression` |
