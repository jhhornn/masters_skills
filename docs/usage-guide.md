# Usage Guide

## How the System Works

This project has three types of AI customizations:

### 1. Skills (`/slash-commands`)
**Multi-step workflows with domain knowledge built in.**

Type `/` in the chat to see all available skills. Examples:

```
/biostat-test-selector
> I have a continuous outcome, 3 independent groups, 
> and about 30 per group. Which test should I use?
```

```
/epi-measures
> Here's my 2x2 table: a=50, b=200, c=20, d=300. 
> Calculate all measures of association.
```

```
/genetics-hardy-weinberg
> In a population of 1000, I observed 810 AA, 180 Aa, 
> and 10 aa. Is this in HWE?
```

The skill automatically loads the relevant formulas, decision trees, and checklists — you don't need to explain the background.

### 2. Agents (`@expert-personas`)
**Persistent expert consultants who think like domain specialists.**

Mention an agent to get domain-specific reasoning:

```
@Biostatistician I have an SPSS output from a logistic 
regression. Can you help me interpret it?
```

```
@Epidemiologist I'm designing a study on pesticide 
exposure and birth defects. What design should I use?
```

```
@Geneticist A man with hemophilia marries a carrier. 
What are the risks for their children?
```

```
@Molecular Biologist I need to clone the BRCA1 gene 
into a pET28a vector. What's my strategy?
```

### 3. Prompts (`/one-shot-tasks`)
**Single-task templates with structured output.**

```
/critique-study
> [paste study abstract or description]
```

```
/design-primers
> I need primers for human GAPDH, for qPCR
```

---

## Tips for Token Efficiency

### DO:
- **Be specific**: "Calculate OR from this 2x2 table: a=50, b=200, c=20, d=300" → immediate answer
- **Use the right tool**: `/biostat-test-selector` for test choice, `@Biostatistician` for extended consulting
- **Provide data upfront**: Don't make the AI ask you for it in follow-ups
- **Use prompts for one-shot tasks**: `/calculate-measures` is faster than explaining what you need

### DON'T:
- Ask generic questions that force the AI to ask 5 clarifying questions
- Use an agent for simple calculations (use a skill instead)
- Paste entire textbook chapters as context

### Cost comparison:
| Approach | Tokens Used (approx) |
|----------|---------------------|
| Raw prompt with full explanation | 2,000–5,000 |
| With skill (pre-loaded knowledge) | 500–1,500 |
| With prompt template | 300–800 |

---

## Common Workflows

### "I need to analyze my assignment data"
1. `/biostat-test-selector` → choose the right test
2. `@Biostatistician` → get the R code and run it
3. `/biostat-interpret-output` → paste output, get interpretation + reporting sentence

### "I need to design a study for my proposal"
1. `/epi-study-design` → choose the design
2. `/biostat-sample-size` → calculate required n
3. `@Epidemiologist` → review for bias and threats to validity

### "I have a genetics problem set"
1. `/genetics-pedigree` → analyze the pedigree
2. `/genetics-hardy-weinberg` → do HWE calculations
3. `@Geneticist` → verify your work and reasoning

### "I have a molecular biology lab report"
1. `/molgen-primer-design` → design/validate primers
2. `/molgen-sequence-analysis` → analyze sequence data
3. `@Molecular Biologist` → explain the technique or troubleshoot

### "I need to make a presentation"
1. `/slide-generator` → give it your topic, notes, and images
2. It generates a `.pptx` file with proper scientific structure
3. Review, tweak content, regenerate if needed
4. Works for conference talks, thesis defenses, journal clubs, seminars
