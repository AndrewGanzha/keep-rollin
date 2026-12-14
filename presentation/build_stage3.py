# -*- coding: utf-8 -*-
"""Stage 3: customer segments/persona, 4P, CustDev and product development."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR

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
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                   Inches(x2), Inches(y2))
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
# SLIDE 8 — SEGMENTS + PERSONA
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "03", "Маркетинг · потребитель")
text(s, 0.65, 0.96, 10.9, 0.6, "Кто наш клиент — и почему ему больно", 28, INK, bold=True)
text(s, 0.67, 1.55, 10.6, 0.3, "Якорный сегмент: прокат с парком 30–100 лотов, где учёт уже не помещается в Excel.", 10.5, MUTED)

segments = [
    ("01", "Малый прокат", "10–30 лотов · 1 админ", "Двойные брони и ручная верификация", False),
    ("02", "Средний прокат", "30–100 лотов · 2–5 админов", "Календарь и пул АКБ не сходятся", True),
    ("03", "Сеть и франшизы", "100+ лотов · несколько точек", "Нет единой аналитики по точкам", False),
]
for i, (num, head, meta, pain, anchor) in enumerate(segments):
    y = 2.0 + i * 1.22
    rect(s, 0.55, y, 7.55, 1.12, WHITE, LINE, 0.8)
    if anchor:
        rect(s, 0.55, y, 0.09, 1.12, LIME, None, radius=0.4)
        tag = rect(s, 6.55, y + 0.14, 1.3, 0.28, INK, None, radius=0.5)
        text(s, 6.62, y + 0.19, 1.16, 0.2, "ЯКОРНЫЙ", 7.2, LIME, bold=True, align=PP_ALIGN.CENTER)
    text(s, 0.8, y + 0.16, 0.42, 0.24, num, 8.5, TEAL, bold=True)
    text(s, 1.22, y + 0.13, 2.25, 0.28, head, 12.2, INK, bold=True)
    text(s, 1.22, y + 0.45, 2.4, 0.25, meta, 8.4, MUTED)
    text(s, 3.85, y + 0.42, 2.55, 0.5, pain, 8.8, INK2, line_spacing=1.05)

# persona
rect(s, 8.35, 2.0, 4.33, 3.9, INK, None)
label(s, 8.6, 2.22, 3.4, "Якорный клиент", LIME, 9)
text(s, 8.6, 2.52, 3.5, 0.35, "Антон, 36", 18, WHITE, bold=True)
text(s, 8.6, 2.9, 3.7, 0.28, "Владелец проката: 40 лотов, 2 точки", 8.7, RGBColor(0xC9, 0xD7, 0xD3))
text(s, 8.6, 3.25, 3.75, 0.7,
     "«Я не вижу, где теряю брони и батареи»", 10.5, LIME, italic=True, line_spacing=1.08)
line(s, 8.6, 4.02, 12.42, 4.02, RGBColor(0x39, 0x55, 0x50), 0.8)
rows = [
    ("ЦЕЛЬ", "Загрузить парк и видеть доходность"),
    ("БОЛЬ", "Excel, звонки, ручной учёт АКБ"),
    ("ТРИГГЕР", "Рост парка или вторая точка"),
    ("ЦЕНА", "20–30 тыс. ₽/мес — гипотеза"),
]
for i, (head, body) in enumerate(rows):
    y = 4.15 + i * 0.42
    text(s, 8.6, y, 0.85, 0.2, head, 6.8, TEAL, bold=True)
    text(s, 9.45, y - 0.02, 2.95, 0.3, body, 8.5, WHITE)

# JTBD band
rect(s, 0.55, 6.1, 12.13, 0.66, INK, None)
text(s, 0.8, 6.24, 0.7, 0.24, "JTBD", 8.2, LIME, bold=True)
text(s, 1.45, 6.22, 10.95, 0.34,
     "Когда парк растёт, я хочу видеть занятость и АКБ в одном окне, чтобы не терять брони и не покупать лишние батареи.",
     9.4, WHITE, bold=True)

footer(s, 8)

# ============================================================
# SLIDE 9 — 4P
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "03", "Маркетинг · 4P")
text(s, 0.65, 0.96, 10.2, 0.6, "4P: как выходим на рынок", 28, INK, bold=True)
text(s, 0.67, 1.55, 10.6, 0.3, "Продукт → цена → каналы → продвижение. Каждый элемент опирается на боль клиента.", 10.5, MUTED)

mix = [
    ("P1", "ПРОДУКТ", TEAL, [
        "Один контур: календарь + АКБ",
        "Верификация и аудит",
        "Свой домен и бренд",
    ], "Экономия времени админа"),
    ("P2", "ЦЕНА", TEAL_DARK, [
        "Подписка 20–30 тыс. ₽/мес",
        "Онбординг 50 тыс. ₽",
        "Дешевле, чем 1–2 админа",
    ], "Готовность платить"),
    ("P3", "КАНАЛЫ", AMBER, [
        "Прямые продажи владельцам",
        "Партнёры-интеграторы",
        "Демо на реальном парке",
    ], "Конверсия демо → пилот"),
    ("P4", "ПРОДВИЖЕНИЕ", CORAL, [
        "Кейсы с расчётом эффекта",
        "Отраслевые Telegram-чаты",
        "Рефералки и вебинары",
    ], "Стоимость лида"),
]
for i, (p, head, color, items, metric) in enumerate(mix):
    x = 0.55 + i * 3.07
    rect(s, x, 2.05, 2.93, 3.72, WHITE, LINE, 0.8)
    rect(s, x, 2.05, 2.93, 0.08, color, None, radius=0.3)
    text(s, x + 0.22, 2.28, 0.55, 0.24, p, 8.8, color, bold=True)
    text(s, x + 0.22, 2.55, 2.5, 0.3, head, 12.5, INK, bold=True)
    text(s, x + 0.22, 3.05, 2.5, 2.4,
         "\n".join("— " + it for it in items), 9.6, MUTED, line_spacing=1.2, space_after=7)
    line(s, x + 0.22, 4.58, x + 2.72, 4.58, LINE, 0.7)
    text(s, x + 0.22, 4.72, 2.5, 0.2, "МЕТРИКА", 6.8, MUTED, bold=True)
    text(s, x + 0.22, 4.96, 2.5, 0.4, metric, 8.8, color, bold=True, line_spacing=1.05)

# positioning
rect(s, 0.55, 6.02, 12.13, 0.7, INK, None)
text(s, 0.8, 6.16, 1.7, 0.24, "ПОЗИЦИОНИРОВАНИЕ", 7.8, LIME, bold=True)
text(s, 2.45, 6.14, 9.95, 0.34,
     "Операционная система проката, а не ещё одна CRM.", 10.5, WHITE, bold=True)

footer(s, 9)

# ============================================================
# SLIDE 10 — CUSTDEV + PRODUCT DEVELOPMENT
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "03", "Маркетинг · CustDev")
text(s, 0.65, 0.96, 10.9, 0.6, "CustDev: проверяем боль, а не идею", 28, INK, bold=True)
text(s, 0.67, 1.55, 10.8, 0.3, "10–15 интервью с владельцами и админами. Слушаем процесс, а не оценку концепции.", 10.5, MUTED)

# hypotheses
rect(s, 0.55, 2.02, 7.55, 3.95, WHITE, LINE, 0.8)
text(s, 0.82, 2.22, 4.4, 0.28, "ЧЕТЫРЕ ГИПОТЕЗЫ", 9.2, TEAL_DARK, bold=True)
text(s, 0.82, 2.5, 6.8, 0.28, "Что должно подтвердиться, чтобы идти в пилот", 8.8, MUTED)
hypotheses = [
    ("H1", "Двойные брони стоят денег", "Проверяем: последний случай и потери"),
    ("H2", "Пул АКБ — узкое место", "Проверяем: как считают остатки"),
    ("H3", "Готовы платить 20–30 тыс. ₽", "Проверяем: бюджет на софт"),
    ("H4", "Аналитика влияет на решение", "Проверяем: какие отчёты нужны"),
]
for i, (h, head, check) in enumerate(hypotheses):
    y = 2.95 + i * 0.72
    text(s, 0.82, y, 0.4, 0.22, h, 8.5, TEAL, bold=True)
    text(s, 1.28, y - 0.04, 3.05, 0.28, head, 10.2, INK, bold=True)
    text(s, 1.28, y + 0.27, 5.8, 0.26, check, 8.3, MUTED)
    if i < 3:
        line(s, 0.82, y + 0.58, 7.75, y + 0.58, LINE, 0.7)

# product development
rect(s, 8.3, 2.02, 4.38, 3.95, INK, None)
label(s, 8.55, 2.22, 3.7, "Развитие продукта", LIME, 9)
text(s, 8.55, 2.55, 3.7, 0.55, "Три шага, чтобы не строить вслепую", 12.2, WHITE, bold=True, line_spacing=1.05)
steps = [
    ("01", "5 интервью", "Карта процесса и болей"),
    ("02", "10 интервью", "Ценность, цена, онбординг"),
    ("03", "Пилот", "Доработка и первый кейс"),
]
for i, (num, head, body) in enumerate(steps):
    y = 3.25 + i * 0.78
    text(s, 8.55, y, 0.35, 0.22, num, 8.0, TEAL, bold=True)
    text(s, 8.95, y - 0.03, 3.4, 0.26, head, 10.2, LIME, bold=True)
    text(s, 8.95, y + 0.25, 3.4, 0.26, body, 8.3, RGBColor(0xD7, 0xE2, 0xDE))
    if i < 2:
        line(s, 8.55, y + 0.64, 12.42, y + 0.64, RGBColor(0x33, 0x50, 0x4B), 0.7)

# decision rule
rect(s, 0.55, 6.1, 12.13, 0.66, PALE_TEAL, None)
text(s, 0.8, 6.24, 2.1, 0.24, "СИГНАЛ К ПИЛОТУ", 7.8, TEAL_DARK, bold=True)
text(s, 2.55, 6.22, 9.9, 0.34,
     "3 из 5 интервью подтверждают боль и готовность платить.", 9.8, TEAL_DARK, bold=True)

footer(s, 10)

prs.save(str(OUT))
print(OUT)
