# Public Health Biotechnology — AI Skills & Agents

A collection of reusable AI skills, agents, and prompts for master's-level coursework in **Public Health Biotechnology**. Designed to save tokens, reduce repetitive prompting, and give you expert-level AI assistance across four core domains:

| Domain | Skills Included |
|--------|----------------|
| **Epidemiology** | Study design critique, measures of association, outbreak investigation |
| **Medical Biostatistics** | Test selection, sample size calculation, regression modeling, output interpretation |
| **Human Genetics** | Pedigree analysis, Hardy-Weinberg equilibrium, population genetics |
| **Molecular Genetics** | Primer design, sequence analysis, gene expression analysis |
| **General Academic** | Scientific PowerPoint slide generator |

## Why Use This?

Instead of writing a long prompt every time you need help with a biostatistics question or a pedigree analysis, these skills pre-load the domain knowledge so the AI already knows:
- The correct formulas and when to apply them
- Decision trees for choosing methods
- How to structure its output for academic work
- Your field's terminology and conventions

**Token savings**: Skills use progressive loading — only the relevant domain knowledge is loaded for each question, not the entire repo.

## Quick Start

### VS Code / GitHub Copilot (Recommended)

```bash
# Clone into your project
git clone https://github.com/YOUR_USERNAME/pub-health-biotech-skills.git
# Copy into your project's .github folder
cp -r pub-health-biotech-skills/skills/ .github/skills/
cp -r pub-health-biotech-skills/agents/ .github/agents/
cp -r pub-health-biotech-skills/prompts/ .github/prompts/
```

Or for personal (cross-project) use:
```bash
cp -r pub-health-biotech-skills/skills/ ~/.agents/skills/
```

Then in VS Code chat, type `/` to see all available skills as slash commands.

### Claude
```bash
cp -r pub-health-biotech-skills/skills/ ~/.claude/skills/
```

### Other LLMs (ChatGPT, Gemini, etc.)
See [docs/llm-compatibility.md](docs/llm-compatibility.md) for copy-paste system prompts.

## Available Commands

| Slash Command | What It Does |
|---------------|--------------|
| `/epi-study-design` | Critique or design an epidemiological study |
| `/epi-measures` | Calculate OR, RR, AR, PAR, NNT from data |
| `/biostat-test-selector` | Choose the right statistical test for your data |
| `/biostat-sample-size` | Calculate required sample size for a study |
| `/biostat-regression` | Select and interpret regression models |
| `/biostat-interpret-output` | Interpret R, SPSS, or Stata output |
| `/genetics-pedigree` | Analyze inheritance patterns from a pedigree |
| `/genetics-hardy-weinberg` | HWE calculations and tests |
| `/molgen-primer-design` | Design PCR primers with validation |
| `/molgen-sequence-analysis` | BLAST, alignment, ORF finding guidance |
| `/molgen-gene-expression` | Analyze differential gene expression data |
| `/slide-generator` | Generate professional scientific PowerPoint slides |

## Available Agents

| Agent | Purpose |
|-------|---------|
| `@epidemiologist` | Expert epidemiology consultation |
| `@biostatistician` | Statistical analysis advisor |
| `@geneticist` | Human genetics and population genetics |
| `@molecular-biologist` | Molecular techniques and gene analysis |

## Project Structure

```
pub-health-biotech-skills/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── skills/              # Domain-specific workflows (progressive loading)
│   ├── epi-*/           # Epidemiology skills
│   ├── biostat-*/       # Biostatistics skills
│   ├── genetics-*/      # Human genetics skills
│   ├── molgen-*/        # Molecular genetics skills
│   └── slide-generator/ # Scientific slide generator (with Python script)
├── agents/              # Expert persona agents
├── prompts/             # One-shot task templates
└── docs/                # Installation and compatibility guides
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to add skills for your own courses or domains.

## License

MIT — use freely for academic purposes.
