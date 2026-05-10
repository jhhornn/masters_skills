# Contributing

Want to add skills for your own courses? Great. Follow the patterns below.

## Adding a New Skill

1. Create a folder under `skills/` with a descriptive, hyphenated name
2. Add a `SKILL.md` with proper frontmatter (see template below)
3. Add reference files under `references/` for domain knowledge
4. Test it locally before submitting a PR

### SKILL.md Template

```markdown
---
name: your-skill-name
description: 'One-line description. Use when: trigger phrases. Triggers: "keyword1", "keyword2".'
---

# Skill Title

## When to Use
- Bullet points describing when this skill is helpful

## Procedure
1. Step-by-step instructions the AI follows
2. Reference [domain knowledge](./references/your-reference.md) as needed
3. Produce structured output

## Output Format
- What the AI should return
```

### Key Rules

- **`name` must match folder name** exactly (lowercase, hyphens only)
- **`description` must contain trigger words** — this is how the AI decides to load your skill
- **Keep SKILL.md under 500 lines** — put detailed knowledge in `references/`
- **Use relative paths** (`./references/file.md`) for all file references
- **Think "cheat sheet" not "textbook"** — concise, structured facts

## Adding References

Reference files go in `skills/<name>/references/`. Good reference files are:
- Decision trees (flowcharts in markdown)
- Formula sheets (with variable definitions)
- Checklists (step-by-step verification)
- Quick-lookup tables

## Naming Conventions

| Domain | Prefix |
|--------|--------|
| Epidemiology | `epi-` |
| Biostatistics | `biostat-` |
| Human Genetics | `genetics-` |
| Molecular Genetics | `molgen-` |
| Bioinformatics | `bioinfo-` |
| Pharmacology | `pharm-` |
| Immunology | `immuno-` |
| Microbiology | `micro-` |

## Testing Your Skill

1. Copy your skill folder to `~/.agents/skills/` (or `.github/skills/` in a project)
2. Open VS Code, type `/your-skill-name` in Copilot Chat
3. Try several prompts that should trigger it
4. Verify the AI loads the right references and produces correct output
