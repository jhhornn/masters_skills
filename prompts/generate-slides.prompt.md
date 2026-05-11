---
description: "Generate a professional scientific PowerPoint presentation from your materials"
agent: "agent"
---

Create a scientific PowerPoint presentation from the materials I'll provide. Follow these rules strictly:

1. **Gather my input**: title, author/affiliation, content/notes, images (if any), references, color preference
2. **Structure** the deck as a proper scientific presentation:
   - Title slide → Outline → Background → Objectives → Methods → Results → Discussion → Conclusions → References → Thank You
3. **Design rules** (non-negotiable):
   - White background, dark navy titles, near-black body text (unless I specify colors)
   - Sans-serif font only (Calibri or Arial), titles 28–36pt, body 20–24pt
   - **6×6 rule**: max 6 bullets per slide, max 6 words per bullet
   - One key message per slide
   - Slide numbers on every slide except the title
   - Every figure gets a caption
   - No clip art, no WordArt, no gradients, no busy backgrounds
   - Must NOT look AI-generated — clean, professional, proportional
4. **Generate** the `.pptx` file using python-pptx
5. **Add presenter notes** with talking points for each slide
6. **Quality check**: consistent fonts, alignment, spacing, adequate white space

Use `pip install python-pptx Pillow` if not already installed.
