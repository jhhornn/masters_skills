# Installation Guide

## Option 1: VS Code / GitHub Copilot (Full integration)

### Project-level (recommended for a specific course)
```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/pub-health-biotech-skills.git

# Copy into your project's .github folder
mkdir -p .github/skills .github/agents .github/prompts
cp -r pub-health-biotech-skills/skills/* .github/skills/
cp -r pub-health-biotech-skills/agents/* .github/agents/
cp -r pub-health-biotech-skills/prompts/* .github/prompts/
```

### Personal (works across all your projects)
```bash
# Skills (available as slash commands everywhere)
cp -r pub-health-biotech-skills/skills/* ~/.agents/skills/

# Agents and prompts go to your VS Code user prompts folder
# macOS:
cp pub-health-biotech-skills/agents/* ~/Library/Application\ Support/Code/User/prompts/
cp pub-health-biotech-skills/prompts/* ~/Library/Application\ Support/Code/User/prompts/

# Windows:
# cp agents/* %APPDATA%\Code\User\prompts\
# cp prompts/* %APPDATA%\Code\User\prompts\

# Linux:
# cp agents/* ~/.config/Code/User/prompts/
# cp prompts/* ~/.config/Code/User/prompts/
```

### Verify installation
1. Open VS Code
2. Open GitHub Copilot Chat (Ctrl+Shift+I / Cmd+Shift+I)
3. Type `/` — you should see the skills listed (e.g., `/biostat-test-selector`)
4. Type `@` — you should see the agents listed (e.g., `@Epidemiologist`)

---

## Option 2: Claude (Anthropic)

### Project-level
```bash
mkdir -p .claude/skills
cp -r pub-health-biotech-skills/skills/* .claude/skills/
```

### Personal
```bash
cp -r pub-health-biotech-skills/skills/* ~/.claude/skills/
```

---

## Option 3: Cursor / Windsurf / Other AI Editors

Most AI editors will read `.github/` conventions:
```bash
mkdir -p .github/skills .github/agents .github/prompts
cp -r pub-health-biotech-skills/skills/* .github/skills/
cp -r pub-health-biotech-skills/agents/* .github/agents/
cp -r pub-health-biotech-skills/prompts/* .github/prompts/
```

---

## Option 4: Any LLM (ChatGPT, Gemini, etc.)

See [llm-compatibility.md](llm-compatibility.md) for copy-paste system prompts.

---

## Updating

```bash
cd pub-health-biotech-skills
git pull origin main
# Then re-copy the files to your target location
```

## Selective Installation

Don't need all domains? Only copy what you need:

```bash
# Only biostatistics
cp -r pub-health-biotech-skills/skills/biostat-* ~/.agents/skills/

# Only epidemiology
cp -r pub-health-biotech-skills/skills/epi-* ~/.agents/skills/

# Only genetics (human + molecular)
cp -r pub-health-biotech-skills/skills/genetics-* ~/.agents/skills/
cp -r pub-health-biotech-skills/skills/molgen-* ~/.agents/skills/
```
