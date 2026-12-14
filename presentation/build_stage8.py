# -*- coding: utf-8 -*-
"""Final slides: conclusions and next steps."""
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
# SLIDE 15 — CONCLUSIONS
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "08", "Выводы")
text(s, 0.65, 0.96, 10.8, 0.6, "Выводы: что уже понятно", 30, INK, bold=True)
text(s, 0.67, 1.55, 10.8, 0.3, "Пять выводов, которые определяют решение по проекту.", 10.5, MUTED)

conclusions = [
    ("01", "Проблема подтверждена логикой", "Ручной учёт брони и АКБ создаёт потери. Следующий шаг — поле."),
    ("02", "Ценность — в целостности", "Оператору нужен один контур, а не ещё одна отдельная функция."),
    ("03", "Модель простая и дешёвая", "Подписка + онбординг; 4 человека, 8 недель, 200 тыс. ₽."),
    ("04", "Экономика сходится", "Окупаемость 12 месяцев, NPV 575 тыс. ₽, ROI 399%."),
    ("05", "Главный риск — спрос", "Готовность платить проверяем CustDev и пилотами."),
]
for i, (num, head, body) in enumerate(conclusions):
    y = 2.05 + i * 0.76
    text(s, 0.58, y + 0.04, 0.45, 0.24, num, 9.0, TEAL, bold=True)
    text(s, 1.08, y - 0.03, 7.55, 0.3, head, 13.2, INK, bold=True)
    text(s, 1.08, y + 0.32, 7.55, 0.3, body, 9.4, MUTED)
    if i < 4:
        line(s, 0.55, y + 0.65, 8.55, y + 0.65, LINE, 0.8)

# main conclusion card
rect(s, 9.1, 2.02, 3.58, 3.85, INK, None)
label(s, 9.35, 2.22, 3.0, "Главный вывод", LIME, 8.8)
text(s, 9.35, 2.55, 3.1, 1.15,
     "Запускать пилот. Масштабировать — после подтверждения спроса.",
     17, WHITE, bold=True, line_spacing=1.1)
line(s, 9.35, 3.85, 12.42, 3.85, RGBColor(0x33, 0x50, 0x4B), 0.8)
text(s, 9.35, 4.0, 3.1, 0.3, "ПЕССИМИСТИЧНЫЙ СЦЕНАРИЙ", 6.8, TEAL, bold=True)
text(s, 9.35, 4.28, 3.1, 0.55, "20 месяцев — на 2 месяца выше цели 18 месяцев.", 8.4,
     RGBColor(0xD7, 0xE2, 0xDE), line_spacing=1.1)
text(s, 9.35, 5.18, 3.1, 0.55, "GO — пилот.\nNO-GO — масштабирование без спроса.", 8.8, LIME, bold=True, line_spacing=1.2)

footer(s, 15)

# ============================================================
# SLIDE 16 — RESULTS & NEXT STEPS
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "08", "Итоги")
text(s, 0.65, 0.96, 10.8, 0.6, "Итоги: от пилота к 10 тенантам", 30, INK, bold=True)
text(s, 0.67, 1.55, 11.4, 0.3, "Три горизонта с понятными воротами. Без маркетингового бюджета — через прямые контакты.", 10.5, MUTED)

stages = [
    ("0–2 месяца", "ПРОВЕРИТЬ", TEAL, [
        "10–15 CustDev-интервью",
        "3 пилота на реальном парке",
        "Карта процесса и болей",
    ], "3 из 5 интервью"),
    ("3–6 месяцев", "ДОКАЗАТЬ", TEAL_DARK, [
        "5 платящих тенантов",
        "0 двойных броней",
        "Onboarding ≤ 1 день",
    ], "5 платящих тенантов"),
    ("7–12 месяцев", "МАСШТАБИРОВАТЬ", AMBER, [
        "10 платящих тенантов",
        "Окупаемость 12 месяцев",
        "NPS ≥ 40",
    ], "10 тенантов к 12 мес"),
]
for i, (period, head, color, items, gate) in enumerate(stages):
    x = 0.55 + i * 4.08
    rect(s, x, 2.02, 3.9, 3.55, WHITE, LINE, 0.8)
    rect(s, x, 2.02, 3.9, 0.08, color, None, radius=0.3)
    text(s, x + 0.25, 2.28, 3.2, 0.3, period, 16, INK, bold=True)
    text(s, x + 0.25, 2.68, 3.2, 0.25, head, 8.0, color, bold=True)
    text(s, x + 0.25, 3.12, 3.4, 2.1,
         "\n".join("— " + it for it in items), 9.5, MUTED, line_spacing=1.2, space_after=8)
    line(s, x + 0.25, 4.58, x + 3.62, 4.58, LINE, 0.7)
    text(s, x + 0.25, 4.72, 3.2, 0.2, "ВОРОТА", 6.8, color, bold=True)
    text(s, x + 0.25, 4.98, 3.2, 0.3, gate, 9.0, INK, bold=True)

# decision band
rect(s, 0.55, 5.95, 12.13, 0.75, INK, None)
text(s, 0.8, 6.12, 1.8, 0.24, "РЕШЕНИЕ", 8.2, LIME, bold=True)
text(s, 2.12, 6.08, 10.35, 0.38,
     "Старт пилота. Точка пересмотра — после 5 интервью и 3 пилотов.",
     10.4, WHITE, bold=True)
text(s, 0.55, 6.82, 12.15, 0.22,
     "Дальше: подтвердить готовность платить, удержать 0 двойных броней и выйти на 10 тенантов.",
     7.8, MUTED, italic=True)

footer(s, 16)

prs.save(str(OUT))
print(OUT)
