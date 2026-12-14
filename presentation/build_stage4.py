# -*- coding: utf-8 -*-
"""Stage 4: project budget, team and schedule."""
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
CORAL = RGBColor(0xE8, 0x6A, 0x4F)
AMBER = RGBColor(0xC2, 0x8A, 0x1E)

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
# SLIDE 11 — COST & DURATION
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "04", "Стоимость и продолжительность")
text(s, 0.65, 0.96, 11.0, 0.6, "8 недель и 200 тыс. ₽ до запуска", 28, INK, bold=True)
text(s, 0.67, 1.55, 11.2, 0.3, "Команда 4 человека. Разработка — 190 тыс. ₽, юристы — 10 тыс. ₽, маркетинг — 0.", 10.5, MUTED)

# KPI cards
kpis = [
    ("8 недель", "разработка и запуск", WHITE, INK, LINE),
    ("4 человека", "PM, backend, frontend, дизайн/QA", WHITE, INK, LINE),
    ("200 тыс. ₽", "полный бюджет проекта", INK, LIME, None),
]
for i, (big, small, fill, big_col, ln) in enumerate(kpis):
    x = 0.55 + i * 4.08
    rect(s, x, 1.95, 3.9, 1.16, fill, ln, 0.8)
    text(s, x + 0.25, 2.1, 3.4, 0.5, big, 24, big_col, bold=True)
    text(s, x + 0.25, 2.65, 3.4, 0.25, small, 8.8,
         RGBColor(0xC9, 0xD7, 0xD3) if i == 2 else MUTED)

# budget
text(s, 0.55, 3.45, 4.0, 0.28, "БЮДЖЕТ", 9.5, TEAL_DARK, bold=True)
text(s, 0.55, 3.72, 5.9, 0.3, "190 тыс. ₽ — разработка; 10 тыс. ₽ — юристы; маркетинг — 0.", 8.8, MUTED)

# stacked bar
bx, by, bw, bh = 0.55, 4.12, 6.0, 0.38
segments = [
    (0.95, INK),
    (0.05, AMBER),
]
cx = bx
for share, color in segments:
    rect(s, cx, by, bw * share, bh, color, None, radius=0.2)
    cx += bw * share

rows = [
    ("Разработка и команда", "190 000 ₽", "95%", INK),
    ("Юридическое сопровождение", "10 000 ₽", "5%", AMBER),
    ("Маркетинг", "0 ₽", "0%", RGBColor(0xD8, 0xDF, 0xD8)),
]
for i, (head, amount, share, color) in enumerate(rows):
    y = 4.72 + i * 0.48
    rect(s, 0.55, y + 0.08, 0.11, 0.11, color, shape_type=MSO_SHAPE.OVAL)
    text(s, 0.8, y, 3.1, 0.26, head, 9.5, INK, bold=True)
    text(s, 4.0, y, 1.35, 0.26, amount, 9.5, INK, bold=True, align=PP_ALIGN.RIGHT)
    text(s, 5.45, y, 1.1, 0.26, share, 9.5, MUTED, align=PP_ALIGN.RIGHT)

text(s, 0.55, 6.2, 6.1, 0.45,
     "Оценка: 4 человека × 8 недель. Материалы и сервисы — 0 ₽ на бесплатных тарифах.",
     7.9, MUTED, italic=True, line_spacing=1.1)

# timeline
text(s, 7.0, 3.45, 4.0, 0.28, "КАЛЕНДАРЬ", 9.5, TEAL_DARK, bold=True)
text(s, 7.0, 3.72, 5.7, 0.3, "8 недель до запуска, дальше — пилоты и прямые продажи", 8.8, MUTED)

phases = [
    ("01", "Недели 1–2", "Контракт, архитектура, дизайн"),
    ("02", "Недели 3–5", "Каталог, календарь, брони"),
    ("03", "Недели 6–7", "Верификация, аналитика, QA"),
    ("04", "Неделя 8", "Запуск и передача"),
]
for i, (num, weeks, body) in enumerate(phases):
    y = 4.18 + i * 0.52
    text(s, 7.0, y, 0.35, 0.22, num, 8.0, TEAL, bold=True)
    text(s, 7.42, y - 0.02, 1.35, 0.24, weeks, 8.8, INK, bold=True)
    text(s, 8.85, y - 0.02, 3.8, 0.3, body, 8.8, MUTED)

# bottom notes
text(s, 0.55, 6.43, 7.3, 0.3, "Первые клиенты — прямые контакты и пилоты, без рекламного бюджета.", 8.5, TEAL_DARK, bold=True)
text(s, 7.95, 6.43, 4.7, 0.3, "Юристы: оферта, договоры, персональные данные", 8.0, MUTED, align=PP_ALIGN.RIGHT)

footer(s, 11)

prs.save(str(OUT))
print(OUT)
