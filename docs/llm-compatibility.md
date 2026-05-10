# Cross-LLM Compatibility Guide

This project is built for VS Code / GitHub Copilot's skill system, but the domain knowledge works with **any** LLM. Here's how to use it on different platforms.

---

## Platform-Specific Instructions

---

### Claude.ai (Anthropic) — Projects ✅ Full Support

Claude Projects is the **best web-platform option** — it supports uploading files as persistent knowledge that loads across all conversations in the project.

#### Setup (one-time per domain):
1. Go to **claude.ai** → Click **Projects** (left sidebar)
2. Click **Create Project** → Name it (e.g., "Biostatistics Assistant")
3. Click **Add Content** → **Upload files**
4. Upload the **SKILL.md** and all files from **references/** for your chosen skill
5. In the **Project Instructions** box, paste:
   ```
   Follow the instructions in SKILL.md. Use the reference files for domain knowledge.
   When asked a question in this domain, follow the Procedure section step by step.
   ```
6. Every conversation in this project now has the skill loaded automatically

#### Recommended project structure:
| Project Name | Files to Upload |
|---|---|
| Epidemiology | `epi-study-design/SKILL.md`, `study-types.md`, `bias-checklist.md`, `epi-measures/SKILL.md`, `formulas.md` |
| Biostatistics | `biostat-test-selector/SKILL.md`, `decision-tree.md`, `assumptions.md`, `biostat-interpret-output/SKILL.md`, `output-patterns.md` |
| Human Genetics | `genetics-pedigree/SKILL.md`, `inheritance-patterns.md`, `genetics-hardy-weinberg/SKILL.md`, `hwe-formulas.md` |
| Molecular Genetics | `molgen-primer-design/SKILL.md`, `design-rules.md`, `molgen-sequence-analysis/SKILL.md`, `tools-guide.md` |
| Slide Generator | `slide-generator/SKILL.md`, `slide-design-rules.md`, `scientific-conventions.md`, `generate_slides.py` |

#### Tips:
- You can combine multiple skills in one project (e.g., all epi + biostat for a methods course)
- Claude reads the uploaded files on-demand, so large reference files don't waste tokens unless relevant
- You can also upload the **agent .md files** as project instructions for the expert persona behavior

---

### ChatGPT (OpenAI) — Custom GPTs & Custom Instructions

ChatGPT offers two methods. As of 2026, ChatGPT supports **Custom GPTs** which are the closest equivalent to skills.

#### Method 1: Custom GPTs (Best — persistent, shareable)
1. Go to **chatgpt.com** → Click your profile → **My GPTs** → **Create a GPT**
2. In the **Configure** tab:
   - **Name**: e.g., "Biostatistics Test Selector"
   - **Description**: Copy the `description` from SKILL.md frontmatter
   - **Instructions**: Copy the full body of SKILL.md (everything below the `---` frontmatter)
3. Under **Knowledge** → Click **Upload files**
   - Upload all files from the `references/` folder
4. Save → Now you can use this GPT anytime from your GPT list

#### Method 2: Custom Instructions (Simpler, limited)
1. Go to **Settings** → **Personalization** → **Custom Instructions**
2. Paste the SKILL.md body into the "How would you like ChatGPT to respond?" box
3. **Limitation**: ~1,500 word limit. For larger skills, paste only the SKILL.md body here and paste reference files into individual conversations when needed

#### Method 3: Start-of-conversation paste
- Simply paste the SKILL.md content at the start of any conversation
- Add: "Use the above as your instructions for this conversation."
- Paste reference files as needed during the conversation

---

### Google Gemini — Gems

1. Go to **gemini.google.com** → Click **Gem manager** (or "Create a Gem")
2. **Name** your Gem (e.g., "Epi Measures Calculator")
3. In the **Instructions** box, paste the SKILL.md body + reference file contents
4. Save → Use the Gem from the Gem picker in any conversation

**Limitation**: Gems don't support file uploads as persistent knowledge (as of mid-2026). You must paste all content into the instructions box directly. Combine SKILL.md + reference files into one block.

---

### Perplexity AI — Collections

1. Create a **Collection** → Add a **System Prompt**
2. Paste the SKILL.md body as the system prompt
3. Reference files can be pasted into individual threads

---

### Microsoft Copilot (copilot.microsoft.com)

- No persistent custom instructions as of mid-2026
- **Method**: Paste SKILL.md content at the start of each conversation
- Works well for one-off use but not for repeated sessions

---

### Local LLMs (Ollama, LM Studio, Open WebUI, etc.)

If you're running local models, these skills work as system prompts:

#### Open WebUI (recommended for local + web-like experience)
1. Go to **Workspace** → **Modelfiles** → **Create**
2. Paste SKILL.md + references as the system prompt
3. Save as a custom model — now available in your model picker

#### Ollama (CLI)
```bash
# Create a Modelfile
cat > biostat.Modelfile << 'EOF'
FROM llama3
SYSTEM """
$(cat skills/biostat-test-selector/SKILL.md)

$(cat skills/biostat-test-selector/references/decision-tree.md)

$(cat skills/biostat-test-selector/references/assumptions.md)
"""
EOF

ollama create biostat-helper -f biostat.Modelfile
ollama run biostat-helper
```

#### LM Studio
1. Open a model → Click the **System Prompt** box
2. Paste skill + reference content
3. Save as a preset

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
| Any presentation | `slide-generator` (works with all domains) |

---

## Platform Support Summary

| Platform | Persistent Skills | File Upload | Agent Personas | Best Method |
|----------|------------------|-------------|----------------|-------------|
| **VS Code / Copilot** | ✅ Native | ✅ | ✅ | Clone into `.github/skills/` |
| **Claude.ai** | ✅ Projects | ✅ Project Knowledge | ✅ Project Instructions | Upload files to Project |
| **ChatGPT** | ✅ Custom GPTs | ✅ GPT Knowledge | ✅ GPT Instructions | Create a Custom GPT |
| **Gemini** | ⚠️ Gems (text only) | ❌ | ⚠️ Text instructions | Paste into Gem |
| **Perplexity** | ⚠️ Collections | ❌ | ⚠️ System prompt | Paste into Collection |
| **Copilot Web** | ❌ | ❌ | ❌ | Paste per conversation |
| **Local (Ollama)** | ✅ Modelfiles | ✅ | ✅ | Create custom Modelfile |
| **Open WebUI** | ✅ Modelfiles | ✅ | ✅ | Create custom model |
