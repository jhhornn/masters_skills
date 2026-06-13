#!/usr/bin/env python3
"""
Scientific Slide Generator
Generates clean, professional PowerPoint presentations for academic use.

Requirements:
    pip install python-pptx Pillow

Usage:
    python generate_slides.py --input slides_data.json --output presentation.pptx
    python generate_slides.py --input slides_data.json --output presentation.pptx --ratio 4:3

Input JSON format: see example at bottom of this file.
"""

import json
import argparse
import os
import sys
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.enum.shapes import MSO_SHAPE
except ImportError:
    print("ERROR: python-pptx is not installed.")
    print("Install it with: pip install python-pptx Pillow")
    sys.exit(1)


# ── Default Color Palette ──────────────────────────────────────────────────

DEFAULT_COLORS = {
    "background": "#FFFFFF",
    "title_text": "#1B2A4A",
    "body_text": "#2D2D2D",
    "accent1": "#4472C4",
    "accent2": "#2E8B8B",
    "divider": "#D9D9D9",
    "highlight": "#C55A11",
    "slide_number": "#888888",
    "subtitle_text": "#555555",
}

# ── Font Defaults ──────────────────────────────────────────────────────────

FONTS = {
    "title_size": Pt(32),
    "subtitle_size": Pt(18),
    "body_size": Pt(20),
    "caption_size": Pt(12),
    "reference_size": Pt(14),
    "slide_number_size": Pt(10),
    "font_family": "Calibri",
}

# ── Slide Dimensions ──────────────────────────────────────────────────────

RATIOS = {
    "16:9": (Inches(13.333), Inches(7.5)),
    "4:3": (Inches(10), Inches(7.5)),
}


def hex_to_rgb(hex_color: str) -> RGBColor:
    """Convert hex color string to RGBColor."""
    h = hex_color.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def set_slide_bg(slide, hex_color: str):
    """Set solid background color for a slide."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(hex_color)


def add_textbox(slide, left, top, width, height, text, font_size, font_color,
                bold=False, italic=False, alignment=PP_ALIGN.LEFT, font_family=None):
    """Add a text box to a slide with specified formatting."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = font_size
    p.font.color.rgb = hex_to_rgb(font_color)
    p.font.bold = bold
    p.font.italic = italic
    p.font.name = font_family or FONTS["font_family"]
    p.alignment = alignment
    return txBox


def add_bullets(slide, left, top, width, height, items, font_size, font_color,
                font_family=None, line_spacing=1.5):
    """Add bulleted text to a slide."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = font_size
        p.font.color.rgb = hex_to_rgb(font_color)
        p.font.name = font_family or FONTS["font_family"]
        p.space_after = Pt(8)
        p.level = 0
        # Bullet character
        p.space_before = Pt(4)
        pPr = p._pPr
        if pPr is None:
            from pptx.oxml.ns import qn
            pPr = p._p.get_or_add_pPr()
        from pptx.oxml.ns import qn
        buNone = pPr.find(qn("a:buNone"))
        if buNone is not None:
            pPr.remove(buNone)
        buChar = pPr.makeelement(qn("a:buChar"), {"char": "•"})
        pPr.append(buChar)

    return txBox


def add_divider_line(slide, left, top, width, color_hex):
    """Add a thin horizontal divider line."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, Pt(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = hex_to_rgb(color_hex)
    shape.line.fill.background()
    return shape


def add_slide_number(slide, number, total, colors, slide_width, slide_height):
    """Add slide number in bottom-right corner."""
    text = f"{number} / {total}"
    add_textbox(
        slide,
        slide_width - Inches(1.2), slide_height - Inches(0.45),
        Inches(1.0), Inches(0.35),
        text, FONTS["slide_number_size"],
        colors.get("slide_number", DEFAULT_COLORS["slide_number"]),
        alignment=PP_ALIGN.RIGHT,
    )


def add_image_safe(slide, image_path, left, top, width=None, height=None):
    """Add an image to slide, with error handling for missing files."""
    if not os.path.isfile(image_path):
        # Add placeholder text instead
        add_textbox(
            slide, left, top,
            width or Inches(4), height or Inches(3),
            f"[Image not found: {image_path}]",
            FONTS["caption_size"], DEFAULT_COLORS["highlight"],
            italic=True,
        )
        return None
    kwargs = {"image_file": image_path, "left": left, "top": top}
    if width:
        kwargs["width"] = width
    if height:
        kwargs["height"] = height
    return slide.shapes.add_picture(**kwargs)


# ── Slide Builders ─────────────────────────────────────────────────────────

def build_title_slide(prs, data, colors, sw, sh):
    """Title slide: title, subtitle, author, affiliation, date."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    set_slide_bg(slide, colors["background"])

    # Title
    add_textbox(
        slide, Inches(1), Inches(1.8), sw - Inches(2), Inches(1.5),
        data.get("title", "Presentation Title"),
        Pt(36), colors["title_text"], bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Divider
    add_divider_line(slide, Inches(3.5), Inches(3.3), sw - Inches(7), colors["accent1"])

    # Author
    author = data.get("author", "")
    if author:
        add_textbox(
            slide, Inches(1), Inches(3.6), sw - Inches(2), Inches(0.5),
            author, Pt(20), colors["subtitle_text"],
            alignment=PP_ALIGN.CENTER,
        )

    # Affiliation
    affiliation = data.get("affiliation", "")
    if affiliation:
        add_textbox(
            slide, Inches(1), Inches(4.2), sw - Inches(2), Inches(0.5),
            affiliation, Pt(16), colors["subtitle_text"],
            italic=True, alignment=PP_ALIGN.CENTER,
        )

    # Date
    date = data.get("date", "")
    if date:
        add_textbox(
            slide, Inches(1), Inches(4.9), sw - Inches(2), Inches(0.4),
            date, Pt(14), colors["slide_number"],
            alignment=PP_ALIGN.CENTER,
        )

    # Logo placeholder
    logo = data.get("logo")
    if logo and os.path.isfile(logo):
        add_image_safe(slide, logo, sw - Inches(2), Inches(0.3), height=Inches(0.8))

    return slide


def build_section_slide(prs, title, colors, sw, sh):
    """Section divider slide — dark accent background, centered title."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, colors["accent1"])

    add_textbox(
        slide, Inches(1.5), Inches(2.5), sw - Inches(3), Inches(2),
        title, Pt(36), "#FFFFFF", bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    # Thin divider under title
    add_divider_line(slide, Inches(4), Inches(4.5), sw - Inches(8), "#FFFFFF")

    return slide


def build_content_slide(prs, slide_data, slide_num, total, colors, sw, sh):
    """Standard content slide with title + bullets and optional image."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, colors["background"])

    title = slide_data.get("title", "")
    bullets = slide_data.get("bullets", [])
    image = slide_data.get("image")
    caption = slide_data.get("caption", "")
    notes = slide_data.get("notes", "")

    # Title
    add_textbox(
        slide, Inches(0.8), Inches(0.4), sw - Inches(1.6), Inches(0.7),
        title, FONTS["title_size"], colors["title_text"], bold=True,
    )

    # Divider under title
    add_divider_line(
        slide, Inches(0.8), Inches(1.15), Inches(2.5), colors["accent1"]
    )

    # Content area
    if image:
        # Two-column: bullets left, image right
        content_width = sw * 0.52
        add_bullets(
            slide, Inches(0.8), Inches(1.5),
            content_width, sh - Inches(2.5),
            bullets, FONTS["body_size"], colors["body_text"],
        )
        img_left = Inches(0.8) + content_width + Inches(0.3)
        img_width = sw - img_left - Inches(0.5)
        pic = add_image_safe(
            slide, image, img_left, Inches(1.5),
            width=img_width, height=Inches(4.0),
        )
        if caption:
            add_textbox(
                slide, img_left, Inches(5.6), img_width, Inches(0.4),
                caption, FONTS["caption_size"], colors["subtitle_text"],
                italic=True, alignment=PP_ALIGN.CENTER,
            )
    else:
        # Full-width bullets
        add_bullets(
            slide, Inches(0.8), Inches(1.5),
            sw - Inches(1.6), sh - Inches(2.5),
            bullets, FONTS["body_size"], colors["body_text"],
        )

    # Slide number
    add_slide_number(slide, slide_num, total, colors, sw, sh)

    # Presenter notes
    if notes:
        slide.notes_slide.notes_text_frame.text = notes

    return slide


def build_two_column_slide(prs, slide_data, slide_num, total, colors, sw, sh):
    """Two-column content slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, colors["background"])

    title = slide_data.get("title", "")
    left_col = slide_data.get("left_column", [])
    right_col = slide_data.get("right_column", [])
    left_header = slide_data.get("left_header", "")
    right_header = slide_data.get("right_header", "")

    # Title
    add_textbox(
        slide, Inches(0.8), Inches(0.4), sw - Inches(1.6), Inches(0.7),
        title, FONTS["title_size"], colors["title_text"], bold=True,
    )
    add_divider_line(slide, Inches(0.8), Inches(1.15), Inches(2.5), colors["accent1"])

    col_width = (sw - Inches(2.2)) / 2

    # Left column header
    if left_header:
        add_textbox(
            slide, Inches(0.8), Inches(1.4), col_width, Inches(0.4),
            left_header, Pt(22), colors["accent1"], bold=True,
        )
    add_bullets(
        slide, Inches(0.8), Inches(1.9), col_width, sh - Inches(3),
        left_col, FONTS["body_size"], colors["body_text"],
    )

    # Right column header
    if right_header:
        add_textbox(
            slide, Inches(0.8) + col_width + Inches(0.6), Inches(1.4),
            col_width, Inches(0.4),
            right_header, Pt(22), colors["accent1"], bold=True,
        )
    add_bullets(
        slide, Inches(0.8) + col_width + Inches(0.6), Inches(1.9),
        col_width, sh - Inches(3),
        right_col, FONTS["body_size"], colors["body_text"],
    )

    add_slide_number(slide, slide_num, total, colors, sw, sh)
    return slide


def build_image_slide(prs, slide_data, slide_num, total, colors, sw, sh):
    """Full-image slide with title and caption."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, colors["background"])

    title = slide_data.get("title", "")
    image = slide_data.get("image", "")
    caption = slide_data.get("caption", "")

    add_textbox(
        slide, Inches(0.8), Inches(0.4), sw - Inches(1.6), Inches(0.7),
        title, FONTS["title_size"], colors["title_text"], bold=True,
    )
    add_divider_line(slide, Inches(0.8), Inches(1.15), Inches(2.5), colors["accent1"])

    # Centered image
    img_width = sw - Inches(3)
    img_left = (sw - img_width) / 2
    add_image_safe(slide, image, img_left, Inches(1.5), width=img_width, height=Inches(4.5))

    if caption:
        add_textbox(
            slide, Inches(1), Inches(6.2), sw - Inches(2), Inches(0.5),
            caption, FONTS["caption_size"], colors["subtitle_text"],
            italic=True, alignment=PP_ALIGN.CENTER,
        )

    add_slide_number(slide, slide_num, total, colors, sw, sh)
    return slide


def build_references_slide(prs, references, slide_num, total, colors, sw, sh):
    """References slide with formatted citations."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, colors["background"])

    add_textbox(
        slide, Inches(0.8), Inches(0.4), sw - Inches(1.6), Inches(0.7),
        "References", FONTS["title_size"], colors["title_text"], bold=True,
    )
    add_divider_line(slide, Inches(0.8), Inches(1.15), Inches(2.5), colors["accent1"])

    txBox = slide.shapes.add_textbox(
        Inches(0.8), Inches(1.5), sw - Inches(1.6), sh - Inches(2.5)
    )
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, ref in enumerate(references):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"{i + 1}. {ref}"
        p.font.size = FONTS["reference_size"]
        p.font.color.rgb = hex_to_rgb(colors["body_text"])
        p.font.name = FONTS["font_family"]
        p.space_after = Pt(6)

    add_slide_number(slide, slide_num, total, colors, sw, sh)
    return slide


def build_table_slide(prs, slide_data, slide_num, total, colors, sw, sh):
    """Content slide with a table."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, colors["background"])

    title = slide_data.get("title", "")
    table_data = slide_data.get("table", {})
    headers = table_data.get("headers", [])
    rows = table_data.get("rows", [])
    notes = slide_data.get("notes", "")
    intro_text = slide_data.get("intro_text", "")

    # Title
    add_textbox(
        slide, Inches(0.8), Inches(0.4), sw - Inches(1.6), Inches(0.7),
        title, FONTS["title_size"], colors["title_text"], bold=True,
    )
    add_divider_line(slide, Inches(0.8), Inches(1.15), Inches(2.5), colors["accent1"])

    top_offset = Inches(1.4)
    if intro_text:
        add_textbox(
            slide, Inches(0.8), top_offset, sw - Inches(1.6), Inches(0.5),
            intro_text, Pt(18), colors["body_text"],
        )
        top_offset = Inches(2.0)

    # Build table
    num_rows = len(rows) + 1  # +1 for header
    num_cols = len(headers)
    table_width = sw - Inches(1.6)
    table_height = Inches(0.4) * num_rows

    tbl = slide.shapes.add_table(
        num_rows, num_cols,
        Inches(0.8), top_offset, table_width, table_height
    ).table

    # Style header row
    for j, hdr in enumerate(headers):
        cell = tbl.cell(0, j)
        cell.text = hdr
        cell.fill.solid()
        cell.fill.fore_color.rgb = hex_to_rgb(colors["accent1"])
        for paragraph in cell.text_frame.paragraphs:
            paragraph.font.size = Pt(16)
            paragraph.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            paragraph.font.bold = True
            paragraph.font.name = FONTS["font_family"]

    # Style data rows
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = tbl.cell(i + 1, j)
            cell.text = str(val)
            if i % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xF2, 0xF2, 0xF2)
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            for paragraph in cell.text_frame.paragraphs:
                paragraph.font.size = Pt(14)
                paragraph.font.color.rgb = hex_to_rgb(colors["body_text"])
                paragraph.font.name = FONTS["font_family"]

    add_slide_number(slide, slide_num, total, colors, sw, sh)

    if notes:
        slide.notes_slide.notes_text_frame.text = notes

    return slide


def build_quote_slide(prs, slide_data, slide_num, total, colors, sw, sh):
    """Slide with a prominent quote/statement."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, colors["background"])

    quote = slide_data.get("quote", "")
    attribution = slide_data.get("attribution", "")
    notes = slide_data.get("notes", "")

    # Large centered quote
    add_textbox(
        slide, Inches(1.5), Inches(1.8), sw - Inches(3), Inches(3),
        f'"{quote}"', Pt(28), colors["accent1"],
        italic=True, alignment=PP_ALIGN.CENTER,
    )

    if attribution:
        add_textbox(
            slide, Inches(1.5), Inches(5.0), sw - Inches(3), Inches(0.5),
            f"— {attribution}", Pt(18), colors["subtitle_text"],
            alignment=PP_ALIGN.CENTER,
        )

    add_slide_number(slide, slide_num, total, colors, sw, sh)

    if notes:
        slide.notes_slide.notes_text_frame.text = notes

    return slide


def build_thankyou_slide(prs, data, colors, sw, sh):
    """Thank you / questions slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, colors["background"])

    add_textbox(
        slide, Inches(1), Inches(2.0), sw - Inches(2), Inches(1.2),
        "Thank You", Pt(44), colors["title_text"], bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    add_divider_line(slide, Inches(3.5), Inches(3.3), sw - Inches(7), colors["accent1"])

    subtitle = data.get("closing_text", "Questions & Discussion")
    add_textbox(
        slide, Inches(1), Inches(3.6), sw - Inches(2), Inches(0.6),
        subtitle, Pt(24), colors["accent1"],
        alignment=PP_ALIGN.CENTER,
    )

    contact = data.get("contact", "")
    if contact:
        add_textbox(
            slide, Inches(1), Inches(4.5), sw - Inches(2), Inches(0.5),
            contact, Pt(16), colors["subtitle_text"],
            alignment=PP_ALIGN.CENTER,
        )

    return slide


# ── Main Generator ─────────────────────────────────────────────────────────

def generate_presentation(data: dict, output_path: str, ratio: str = "16:9"):
    """Generate a complete PowerPoint from structured data."""
    prs = Presentation()
    sw, sh = RATIOS.get(ratio, RATIOS["16:9"])
    prs.slide_width = sw
    prs.slide_height = sh

    # Merge user colors with defaults
    colors = {**DEFAULT_COLORS}
    if "colors" in data:
        colors.update(data["colors"])

    # Update font family if specified
    if "font_family" in data:
        FONTS["font_family"] = data["font_family"]

    slides_data = data.get("slides", [])

    # Count total slides for numbering (excluding title and thank-you)
    content_slides = [s for s in slides_data if s.get("type") not in ("title", "thankyou", "section")]
    total_numbered = len(content_slides)

    # Build slides
    slide_counter = 0
    for sd in slides_data:
        stype = sd.get("type", "content")

        if stype == "title":
            build_title_slide(prs, sd, colors, sw, sh)
        elif stype == "section":
            build_section_slide(prs, sd.get("title", ""), colors, sw, sh)
        elif stype == "two-column":
            slide_counter += 1
            build_two_column_slide(prs, sd, slide_counter, total_numbered, colors, sw, sh)
        elif stype == "image":
            slide_counter += 1
            build_image_slide(prs, sd, slide_counter, total_numbered, colors, sw, sh)
        elif stype == "table":
            slide_counter += 1
            build_table_slide(prs, sd, slide_counter, total_numbered, colors, sw, sh)
        elif stype == "quote":
            slide_counter += 1
            build_quote_slide(prs, sd, slide_counter, total_numbered, colors, sw, sh)
        elif stype == "references":
            slide_counter += 1
            build_references_slide(prs, sd.get("references", []), slide_counter, total_numbered, colors, sw, sh)
        elif stype == "thankyou":
            build_thankyou_slide(prs, sd, colors, sw, sh)
        else:
            slide_counter += 1
            build_content_slide(prs, sd, slide_counter, total_numbered, colors, sw, sh)

    prs.save(output_path)
    print(f"Presentation saved: {output_path}")
    print(f"Total slides: {len(prs.slides)}")
    print(f"Aspect ratio: {ratio}")
    return output_path


# ── CLI ────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Generate scientific PowerPoint slides")
    parser.add_argument("--input", "-i", required=True, help="Path to JSON input file")
    parser.add_argument("--output", "-o", default="presentation.pptx", help="Output .pptx path")
    parser.add_argument("--ratio", "-r", default="16:9", choices=["16:9", "4:3"], help="Aspect ratio")
    args = parser.parse_args()

    with open(args.input, "r") as f:
        data = json.load(f)

    generate_presentation(data, args.output, args.ratio)


if __name__ == "__main__":
    main()


# ── Example JSON Input ────────────────────────────────────────────────────
#
# {
#   "colors": {
#     "background": "#FFFFFF",
#     "title_text": "#1B2A4A",
#     "accent1": "#4472C4"
#   },
#   "font_family": "Calibri",
#   "slides": [
#     {
#       "type": "title",
#       "title": "Impact of Air Pollution on Respiratory Health",
#       "author": "Jane Doe",
#       "affiliation": "Department of Public Health, University of Lagos",
#       "date": "May 2026",
#       "logo": "university_logo.png"
#     },
#     {
#       "type": "content",
#       "title": "Background",
#       "bullets": [
#         "Air pollution is a leading environmental health risk",
#         "PM2.5 linked to increased respiratory morbidity",
#         "Limited data from sub-Saharan Africa",
#         "Need for region-specific exposure assessments"
#       ],
#       "notes": "Emphasize the gap in African data"
#     },
#     {
#       "type": "section",
#       "title": "Methods"
#     },
#     {
#       "type": "two-column",
#       "title": "Study Design Comparison",
#       "left_header": "Strengths",
#       "left_column": ["Large sample size", "Validated instruments", "Multi-site"],
#       "right_header": "Limitations",
#       "right_column": ["Cross-sectional design", "Self-reported outcomes", "Single time point"]
#     },
#     {
#       "type": "content",
#       "title": "Key Results",
#       "bullets": [
#         "OR = 2.3 (95% CI: 1.5–3.6) for PM2.5 exposure",
#         "Dose-response relationship observed",
#         "Effect modification by smoking status"
#       ],
#       "image": "results_figure.png",
#       "caption": "Figure 1. Association between PM2.5 and respiratory symptoms"
#     },
#     {
#       "type": "image",
#       "title": "Exposure Map",
#       "image": "map.png",
#       "caption": "Figure 2. Spatial distribution of PM2.5 across study sites"
#     },
#     {
#       "type": "references",
#       "references": [
#         "WHO (2021). Global Air Quality Guidelines. Geneva.",
#         "Laden F, et al. (2006). NEJM. 354(8):776-780.",
#         "Katoto P, et al. (2019). Environ Int. 127:597-613."
#       ]
#     },
#     {
#       "type": "thankyou",
#       "closing_text": "Questions & Discussion",
#       "contact": "jane.doe@university.edu"
#     }
#   ]
# }
