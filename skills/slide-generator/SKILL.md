---
name: slide-generator
description: 'Generate professional scientific PowerPoint slides from materials, notes, images, and references. Use when: creating presentation slides, making a scientific presentation, building a PowerPoint, formatting slides for a conference or class. Triggers: "make slides", "create presentation", "PowerPoint", "slide deck", "presentation slides", "generate slides", "scientific presentation", "conference talk", "seminar slides".'
argument-hint: 'Topic or materials for the presentation'
---

# Scientific Slide Generator

## When to Use
- Creating presentation slides from notes, papers, or raw materials
- Building a conference or seminar presentation
- Formatting a journal club or lab meeting presentation
- Making slides for a thesis defense or proposal presentation
- Converting bullet points and images into a polished deck

## Important: Dependencies
This skill uses a Python script that requires `python-pptx` and `Pillow`. Install before first use:
```bash
pip install python-pptx Pillow
```

## Procedure

### 1. Gather Input from the User
Ask for ALL of the following (skip what they don't have):

| Input | Required? | Details |
|-------|-----------|---------|
| **Topic / Title** | Yes | The presentation title |
| **Author & Affiliation** | Yes | Name, department, institution, date |
| **Content / Materials** | Yes | Notes, bullet points, paper sections, or text to convert |
| **Images** | Optional | File paths or descriptions of figures to include |
| **References** | Optional | Citations to include on a reference slide |
| **Number of slides** | Optional | Target count (default: auto based on content) |
| **Color scheme** | Optional | Default: white/black/navy. User can specify custom colors |
| **Template** | Optional | "conference", "thesis-defense", "journal-club", "lecture", "poster-talk" |
| **Aspect ratio** | Optional | 16:9 (default) or 4:3 |

### 2. Plan the Slide Deck
Structure the presentation following [scientific conventions](./references/scientific-conventions.md):

**Standard scientific presentation structure:**
1. **Title slide** — Title, author, affiliation, date, institution logo area
2. **Outline/Overview slide** — What you'll cover (optional but professional)
3. **Background/Introduction** — Context, why this matters (2–4 slides)
4. **Objectives/Research Question** — Clear statement (1 slide)
5. **Methods** — Study design, materials, analysis approach (2–4 slides)
6. **Results** — Figures, tables, key findings (3–6 slides)
7. **Discussion** — Interpretation, comparison with literature (2–3 slides)
8. **Conclusions** — Key takeaways, bullet points (1 slide)
9. **Recommendations / Future Directions** — Next steps (1 slide, optional)
10. **References** — Formatted citations (1–2 slides)
11. **Acknowledgments** — Funding, collaborators (1 slide, optional)
12. **Thank You / Questions** — Final slide with contact info

### 3. Apply Design Rules
Follow all rules in [slide design reference](./references/slide-design-rules.md):
- **6×6 rule**: Max 6 bullet points per slide, max 6 words per bullet
- **Font**: Sans-serif only (Calibri, Arial, Helvetica)
- **Title font**: 28–36pt bold
- **Body font**: 20–24pt regular
- **Colors**: White background, black text, navy/dark blue accents (default)
- **One message per slide** — if you need more, split it
- **Figures with captions** — every image gets a label
- **Consistent layout** — same margins, alignment, spacing throughout
- **Slide numbers** on every slide except title
- **No clip art, no WordArt, no gradients** — clean and professional

### 4. Generate the PowerPoint
Use the [generation script](./scripts/generate_slides.py) to build the `.pptx` file:

```bash
python scripts/generate_slides.py --input slides_data.json --output presentation.pptx
```

Or generate the slides programmatically inline using python-pptx following the patterns in the script.

### 5. Quality Check
Before delivering, verify:
- [ ] Every slide has a clear title
- [ ] No slide has more than 6 bullet points
- [ ] Font sizes are consistent throughout
- [ ] All figures have captions/labels
- [ ] References are properly formatted
- [ ] Slide numbers are present (except title slide)
- [ ] Color scheme is consistent
- [ ] No orphan bullets (single bullet on a slide)
- [ ] Alignment is consistent (left-aligned body text)
- [ ] Adequate white space — slides don't look cramped
- [ ] Aspect ratio matches intended display

## Output Format
- **Slide Plan**: Numbered list of slides with title and content summary
- **PowerPoint File**: Generated `.pptx` saved to user's specified path
- **Presenter Notes**: Key talking points added to the notes section of each slide
- **Summary**: Slide count, estimated presentation time (1–2 min/slide)

## Design Defaults

### Color Palette (Default — Scientific Clean)
| Element | Color | Hex |
|---------|-------|-----|
| Background | White | `#FFFFFF` |
| Title text | Dark Navy | `#1B2A4A` |
| Body text | Near Black | `#2D2D2D` |
| Accent 1 | Steel Blue | `#4472C4` |
| Accent 2 | Muted Teal | `#2E8B8B` |
| Divider lines | Light Gray | `#D9D9D9` |
| Highlight | Burnt Orange | `#C55A11` (sparingly) |

### Alternative Palettes (User can request)
- **Minimal**: White, black, single accent gray
- **Warm**: Ivory background, dark brown text, burgundy accent
- **University**: Match user's institution colors (ask for hex codes)
- **Dark**: Dark charcoal background, white text, blue accent

## Templates

### Conference Talk (15–20 min)
12–15 slides: Title → Outline → Background (3) → Objectives → Methods (2) → Results (4) → Discussion (2) → Conclusions → References → Thank You

### Thesis Defense (30–45 min)
25–35 slides: Title → Outline → Literature Review (5) → Objectives/Hypotheses → Methods (4) → Results (8) → Discussion (4) → Conclusions → Recommendations → References (2) → Acknowledgments → Thank You

### Journal Club (15–20 min)
10–15 slides: Title (with paper citation) → Paper Overview → Background → Study Design → Methods → Results (4) → Strengths & Limitations → Clinical/Public Health Implications → Discussion Questions

### Lecture/Seminar (45–60 min)
30–40 slides: Title → Outline → Topic sections with clear transitions → Summary → References

### Short Talk/Poster Talk (5–10 min)
6–10 slides: Title → Background (1) → Objective → Methods → Key Results (2) → Conclusions → Thank You
