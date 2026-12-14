# -*- coding: utf-8 -*-
"""Stage 6: financing sources for the 200k project."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

HERE = Path(__file__).parent
SRC = HERE / "Keep_Rollin_Presentation.pptx"
OUT = HERE / "Keep_Rollin_Presentation.pptx"

INK = RGBColor(0x0E, 0x24, 0x22)
INK2 = RGBColor(0x1B, 0x38, 0x34)
TEAL = RGBColor(0x12, 0xB5, 0xA5)
TEAL_DARK = RGBColor(0x0B, 0x7F, 0x76)
LIME = RGBColor(0xD8, 0xF2, 0x6A)
CREAM = RGBColor(0xF7, 0xF4, 0xEC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
MUTED = RGBColor(0x64, 0x7A, 0x75)
LINE = RGBColor(0xD8, 0xDF, 0xD8)
AMBER = RGBColor(0xC2, 0x8A, 0x1E)
PALE_TEAL = RGBColor(0xE3, 0xF3, 0xEF)

FONT = "Segoe UI"
W, H = 13.333, 7.5

prs = Presentation(str(SRC))
BLANK = prs.slide_layouts[6]


def solid(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color


def no_fill(shape):
    shape.fill.background()


def no_line(shape):
    shape.line.fill.background()


def rect(slide, x, y, w, h, fill=None, line=None, lw=1.0, radius=None,
         shape_type=MSO_SHAPE.ROUNDED_RECTANGLE):
    s = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        no_fill(s)
    else:
        solid(s, fill)
    if line is None:
        no_line(s)
    else:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
    if shape_type == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            s.adjustments[0] = 0.07 if radius is None else radius
        except Exception:
            pass
    s.text_frame.word_wrap = True
    return s


def line(slide, x1, y1, x2, y2, color=TEAL, lw=2.0):
    c = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(lw)
    return c


def text(slide, x, y, w, h, value, size=14, color=INK, bold=False,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.0,
         space_after=0, italic=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0)
    tf.margin_right = Inches(0)
    tf.margin_top = Inches(0)
    tf.margin_bottom = Inches(0)
    for i, ln in enumerate(value.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = ln
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return box


def label(slide, x, y, w, value, color=TEAL, size=10.5):
    return text(slide, x, y, w, 0.3, value.upper(), size=size, color=color, bold=True)


def footer(slide, num):
    text(slide, 0.65, 7.12, 5.0, 0.22, "KEEP ROLLIN  ·  ПРОЕКТНАЯ ПРЕЗЕНТАЦИЯ", 8.5, MUTED, bold=True)
    text(slide, 12.05, 7.12, 0.62, 0.22, f"{num:02d}", 8.5, MUTED, bold=True, align=PP_ALIGN.RIGHT)


def bg(slide, color=CREAM):
    rect(slide, 0, 0, W, H, color, shape_type=MSO_SHAPE.RECTANGLE)


def top_rule(slide, num_txt, section):
    label(slide, 0.65, 0.42, 8.0, f"{num_txt}  ·  {section}")
    line(slide, 0.65, 0.74, 12.68, 0.74, LINE, 1.0)


# ============================================================
# SLIDE 13 — FINANCING
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "06", "Источники финансирования")
text(s, 0.65, 0.96, 11.0, 0.6, "Финансирование: 200 тыс. ₽ без кредита", 28, INK, bold=True)
text(s, 0.67, 1.55, 11.2, 0.3, "75% — собственные средства, 25% — грант. Процентов и долговой нагрузки нет.", 10.5, MUTED)

# structure
text(s, 0.55, 2.05, 4.0, 0.28, "СТРУКТУРА КАПИТАЛА", 9.5, TEAL_DARK, bold=True)
# stacked bar
rect(s, 0.55, 2.42, 7.4 * 0.75, 0.5, INK, None, radius=0.2)
rect(s, 0.55 + 7.4 * 0.75, 2.42, 7.4 * 0.25, 0.5, TEAL, None, radius=0.2)
text(s, 0.8, 2.54, 3.2, 0.24, "150 000 ₽ · 75%", 9.5, LIME, bold=True)
text(s, 0.55 + 7.4 * 0.75 + 0.15, 2.54, 1.8, 0.24, "50 000 ₽ · 25%", 9.5, WHITE, bold=True)

rows = [
    ("Собственные средства", "150 000 ₽", "75%", INK),
    ("Грант / акселератор", "50 000 ₽", "25%", TEAL),
    ("Кредит", "0 ₽", "0%", RGBColor(0xD8, 0xDF, 0xD8)),
]
for i, (head, amount, share, color) in enumerate(rows):
    y = 3.18 + i * 0.48
    rect(s, 0.55, y + 0.08, 0.11, 0.11, color, shape_type=MSO_SHAPE.OVAL)
    text(s, 0.8, y, 3.1, 0.26, head, 9.5, INK, bold=True)
    text(s, 4.35, y, 1.2, 0.26, amount, 9.5, INK, bold=True, align=PP_ALIGN.RIGHT)
    text(s, 5.65, y, 0.8, 0.26, share, 9.5, MUTED, align=PP_ALIGN.RIGHT)

text(s, 0.55, 4.9, 7.4, 0.6,
     "Стоимость капитала — 0%. Залог и график платежей не нужны.",
     10.2, TEAL_DARK, bold=True, line_spacing=1.1)

# right cards
cards = [
    ("СОБСТВЕННЫЕ СРЕДСТВА", "150 000 ₽", "Скорость, полный контроль,\nриск владельца.", WHITE, INK, LINE),
    ("ГРАНТ / АКСЕЛЕРАТОР", "50 000 ₽", "Безвозвратно, но нужны\nзаявка и отчётность.", PALE_TEAL, TEAL_DARK, None),
]
for i, (head, amount, body, fill, color, ln) in enumerate(cards):
    y = 2.05 + i * 1.85
    rect(s, 8.35, y, 4.33, 1.65, fill, ln, 0.8)
    text(s, 8.6, y + 0.2, 3.7, 0.24, head, 7.8, color, bold=True)
    text(s, 8.6, y + 0.48, 3.6, 0.38, amount, 19, color, bold=True)
    text(s, 8.6, y + 0.96, 3.75, 0.55, body, 8.6, MUTED, line_spacing=1.12)

# risk / fallback
rect(s, 0.55, 5.82, 8.3, 0.9, INK, None)
text(s, 0.8, 5.96, 1.3, 0.22, "ЕСЛИ ГРАНТА НЕТ", 7.6, LIME, bold=True)
text(s, 2.05, 5.94, 6.55, 0.62,
     "Добираем 50 тыс. ₽ из собственных средств или переносим часть работ на следующий цикл.",
     8.8, WHITE, line_spacing=1.08)

# conclusion
text(s, 9.0, 5.95, 3.6, 0.62,
     "Долговая нагрузка — 0.\nРешение — за счёт скорости.", 10.2, TEAL_DARK, bold=True, line_spacing=1.15)

footer(s, 13)

prs.save(str(OUT))
print(OUT)
