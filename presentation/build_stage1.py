# -*- coding: utf-8 -*-
"""Stage 1 deck (short version): Keep Rollin — rationale and goal tree."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE

OUT = Path(__file__).with_name("Keep_Rollin_Stage1_Initiation.pptx")

# ---------- palette ----------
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
PALE_TEAL = RGBColor(0xE3, 0xF3, 0xEF)

FONT = "Segoe UI"
W, H = 13.333, 7.5

prs = Presentation()
prs.slide_width = Inches(W)
prs.slide_height = Inches(H)
BLANK = prs.slide_layouts[6]


def solid(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color


def no_fill(shape):
    shape.fill.background()


def no_line(shape):
    shape.line.fill.background()


def rect(slide, x, y, w, h, fill=None, line=None, lw=1.0, radius=None,
         shape_type=MSO_SHAPE.ROUNDED_RECTANGLE, dash=None):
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
        if dash:
            s.line.dash_style = dash
    if shape_type == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            s.adjustments[0] = 0.08 if radius is None else radius
        except Exception:
            pass
    s.text_frame.word_wrap = True
    return s


def line(slide, x1, y1, x2, y2, color=TEAL, lw=2.0, dash=None):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                   Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(lw)
    if dash:
        c.line.dash_style = dash
    return c


def tb(slide, x, y, w, h, margins=(0, 0, 0, 0), anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(margins[0])
    tf.margin_right = Inches(margins[1])
    tf.margin_top = Inches(margins[2])
    tf.margin_bottom = Inches(margins[3])
    return box


def text(slide, x, y, w, h, value, size=14, color=INK, bold=False,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.0,
         space_after=0, margins=(0, 0, 0, 0), italic=False, font=FONT):
    box = tb(slide, x, y, w, h, margins=margins, anchor=anchor)
    tf = box.text_frame
    tf.vertical_anchor = anchor
    lines = value.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = ln
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return box


def label(slide, x, y, w, value, color=TEAL, size=10.5):
    return text(slide, x, y, w, 0.3, value.upper(), size=size, color=color, bold=True)


def footer(slide, num, dark=False):
    col = RGBColor(0x93, 0xA8, 0xA3) if dark else MUTED
    text(slide, 0.65, 7.12, 5.0, 0.22, "KEEP ROLLIN  ·  ПРОЕКТНАЯ ПРЕЗЕНТАЦИЯ", 8.5, col, bold=True)
    text(slide, 12.05, 7.12, 0.62, 0.22, f"{num:02d}", 8.5, col, bold=True, align=PP_ALIGN.RIGHT)


def bg(slide, color=CREAM):
    rect(slide, 0, 0, W, H, color, shape_type=MSO_SHAPE.RECTANGLE)


def top_rule(slide, num_txt, section):
    label(slide, 0.65, 0.42, 8.0, f"{num_txt}  ·  {section}")
    line(slide, 0.65, 0.74, 12.68, 0.74, LINE, 1.0)


# ============================================================
# SLIDE 1 — TITLE
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s, INK)

c = rect(s, 8.35, 0.55, 4.65, 4.65, None, RGBColor(0x2B, 0x4A, 0x45), 1.0, shape_type=MSO_SHAPE.OVAL)
c2 = rect(s, 9.05, 1.25, 3.25, 3.25, None, RGBColor(0x33, 0x55, 0x50), 1.0, shape_type=MSO_SHAPE.OVAL)

# route motif
line(s, 8.55, 5.95, 9.55, 5.35, TEAL, 2.0, MSO_LINE_DASH_STYLE.ROUND_DOT)
line(s, 9.55, 5.35, 10.55, 5.62, TEAL, 2.0, MSO_LINE_DASH_STYLE.ROUND_DOT)
line(s, 10.55, 5.62, 11.55, 5.25, TEAL, 2.0, MSO_LINE_DASH_STYLE.ROUND_DOT)
line(s, 11.55, 5.25, 12.45, 5.55, TEAL, 2.0, MSO_LINE_DASH_STYLE.ROUND_DOT)
for px, py in [(8.55, 5.95), (9.55, 5.35), (10.55, 5.62), (11.55, 5.25), (12.45, 5.55)]:
    rect(s, px - 0.055, py - 0.055, 0.11, 0.11, LIME, shape_type=MSO_SHAPE.OVAL)

# bike
for cx in (9.18, 11.66):
    rect(s, cx - 0.66, 4.86 - 0.66, 1.32, 1.32, None, LIME, 4.0, shape_type=MSO_SHAPE.OVAL)
    rect(s, cx - 0.075, 4.86 - 0.075, 0.15, 0.15, LIME, shape_type=MSO_SHAPE.OVAL)
line(s, 9.18, 4.86, 10.15, 3.72, LIME, 4.5)
line(s, 10.15, 3.72, 10.56, 4.86, LIME, 4.5)
line(s, 10.56, 4.86, 9.18, 4.86, LIME, 4.5)
line(s, 10.15, 3.72, 11.36, 3.55, LIME, 4.5)
line(s, 11.36, 3.55, 11.66, 4.86, LIME, 4.5)
line(s, 10.56, 4.86, 11.66, 4.86, LIME, 3.0)
line(s, 9.98, 3.69, 10.32, 3.69, LIME, 5.0)
line(s, 11.22, 3.5, 11.52, 3.42, LIME, 5.0)
b = rect(s, 9.63, 4.17, 0.62, 0.27, TEAL, None, radius=0.25)
b.rotation = 24
text(s, 9.73, 4.19, 0.5, 0.2, "АКБ", 7.5, INK, bold=True, align=PP_ALIGN.CENTER)

label(s, 0.72, 0.62, 6.4, "Инициация · этап 1", LIME, 11)
text(s, 0.68, 1.12, 7.4, 0.4, "SaaS-платформа для аренды", 18, RGBColor(0xB7, 0xC9, 0xC4), bold=True)
text(s, 0.64, 1.55, 7.4, 1.9, "Keep Rollin", 72, WHITE, bold=True, line_spacing=0.9)
text(s, 0.68, 3.45, 7.1, 0.95, "Электробайки и аккумуляторы.\nОдин код — много прокатов.", 27, LIME, bold=True, line_spacing=1.05)
text(s, 0.70, 4.68, 6.7, 0.8,
     "Платформа для операторов краткосрочной аренды:\nкаталог, календарь, брони, пул АКБ, верификация и аналитика.",
     13, RGBColor(0xC9, 0xD7, 0xD3), line_spacing=1.25)

line(s, 0.70, 6.35, 7.2, 6.35, RGBColor(0x33, 0x50, 0x4B), 1.0)
text(s, 0.70, 6.52, 2.0, 0.3, "2026", 11, LIME, bold=True)
footer(s, 1, dark=True)

# ============================================================
# SLIDE 2 — AGENDA
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "00", "Структура презентации")
text(s, 0.65, 1.02, 8.5, 0.7, "Семь шагов — от идеи до окупаемости", 30, INK, bold=True)
text(s, 0.67, 1.72, 6.2, 0.35, "Каждый этап проверяем отдельно: логика → цифры → решение.", 12, MUTED)

items = [
    ("01", "Инициация", "Обоснование, цель, дерево целей", True),
    ("02", "Бизнес-модель", "Остервальдер: 9 блоков", False),
    ("02.1", "PESTEL + SWOT", "Внешняя среда и позиция", False),
    ("03", "Маркетинг", "4P + CustDev: потребитель глубже", False),
    ("04", "Стоимость и сроки", "Бюджет, команда, календарь", False),
    ("05", "Работы и материалы", "Смета, сырьё, итоговая стоимость", False),
    ("06", "Финансирование", "Источники и структура капитала", False),
    ("07", "Эффективность", "Окупаемость, NPV, сценарии", False),
]

for idx, (num, title, sub, active) in enumerate(items):
    col = idx // 4
    row = idx % 4
    x = 0.65 + col * 6.12
    y = 2.32 + row * 1.12
    if active:
        rect(s, x, y, 5.78, 0.96, INK, None)
        num_col, title_col, sub_col = LIME, WHITE, RGBColor(0xB7, 0xC9, 0xC4)
    else:
        rect(s, x, y, 5.78, 0.96, WHITE, LINE, 0.75)
        num_col, title_col, sub_col = TEAL, INK, MUTED
    text(s, x + 0.22, y + 0.19, 0.66, 0.3, num, 13, num_col, bold=True)
    text(s, x + 0.88, y + 0.16, 2.3, 0.3, title, 13.5, title_col, bold=True)
    text(s, x + 0.88, y + 0.48, 4.6, 0.3, sub, 9.5, sub_col)
    if active:
        text(s, x + 4.83, y + 0.26, 0.8, 0.3, "СЕЙЧАС", 8, LIME, bold=True, align=PP_ALIGN.RIGHT)

text(s, 0.67, 6.86, 7.4, 0.25, "Принцип: не защищаем цифры, которые ещё не проверены.", 9.5, MUTED, italic=True)
footer(s, 2)

# ============================================================
# SLIDE 3 — PROBLEM + RATIONALE (one slide)
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "01", "Инициация · обоснование")
text(s, 0.65, 1.0, 10.5, 0.7, "Управление отстаёт от парка", 30, INK, bold=True)
text(s, 0.67, 1.7, 9.5, 0.35, "Четыре ручных процесса → потери выручки. Один контур → управляемый рост.", 12, MUTED)

# left dark panel
rect(s, 0.65, 2.15, 7.55, 4.15, INK, None)
label(s, 0.95, 2.38, 4.8, "Четыре разрыва в управлении", LIME, 9.5)
text(s, 0.95, 2.7, 6.9, 0.35, "Данные в разных местах — решения принимаются вслепую.", 15.5, WHITE, bold=True)

gaps = [
    ("01", "Брони", "Excel и мессенджеры → двойные брони."),
    ("02", "Аккумуляторы", "Пул не связан с календарём → отказ."),
    ("03", "Верификация", "Вручную → простой и человеческий фактор."),
    ("04", "Аналитика", "Нет данных → доходность «на глаз»."),
]
for i, (num, head, body) in enumerate(gaps):
    col = i % 2
    row = i // 2
    x = 0.95 + col * 3.55
    y = 3.22 + row * 1.2
    card = rect(s, x, y, 3.35, 1.02, INK2, None, radius=0.07)
    text(s, x + 0.18, y + 0.12, 0.35, 0.2, num, 8.2, TEAL, bold=True)
    text(s, x + 0.58, y + 0.1, 2.5, 0.25, head, 10.8, LIME, bold=True)
    text(s, x + 0.18, y + 0.48, 2.98, 0.42, body, 8.9, RGBColor(0xD7, 0xE2, 0xDE), line_spacing=1.05)

text(s, 0.95, 5.83, 6.9, 0.25, "Итог: оператор теряет не спрос, а управление.", 9.8, LIME, bold=True)

# right column
text(s, 8.48, 2.23, 4.2, 0.3, "ПОЧЕМУ РАЗРАБОТКА", 9.5, TEAL_DARK, bold=True)
reasons = [
    ("01", "Готовые CRM", "не знают календарь и пул АКБ"),
    ("02", "Агрегаторы", "забирают клиента и данные"),
    ("03", "Один код", "обслуживает много прокатов"),
]
for i, (num, head, body) in enumerate(reasons):
    y = 2.68 + i * 0.78
    line(s, 8.48, y + 0.62, 12.55, y + 0.62, LINE, 0.8)
    text(s, 8.48, y, 0.38, 0.22, num, 8.3, TEAL, bold=True)
    text(s, 8.9, y - 0.02, 1.75, 0.28, head, 10.8, INK, bold=True)
    text(s, 10.55, y - 0.02, 1.98, 0.55, body, 8.9, MUTED, line_spacing=1.05)

rect(s, 8.48, 5.28, 4.2, 0.92, PALE_TEAL, None)
text(s, 8.7, 5.45, 3.8, 0.6,
     "Разработка закрывает разрыв,\nкоторого не закрывают готовые сервисы.",
     10.2, TEAL_DARK, bold=True, line_spacing=1.15)

footer(s, 3)

# ============================================================
# SLIDE 4 — GOAL TREE
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "01", "Инициация · цель и дерево целей")
text(s, 0.65, 0.98, 10.4, 0.65, "Дерево целей: от продукта к окупаемости", 30, INK, bold=True)
text(s, 0.67, 1.64, 9.2, 0.3, "Главная цель декомпозируется в четыре направления и измеримые KPI.", 12, MUTED)

root = rect(s, 0.65, 2.35, 3.18, 2.9, INK, None)
label(s, 0.92, 2.56, 2.6, "Главная цель", LIME, 9.5)
text(s, 0.92, 2.92, 2.65, 1.38,
     "Запустить окупаемую SaaS-платформу для аренды электробайков и АКБ",
     16.5, WHITE, bold=True, line_spacing=1.08)
line(s, 0.92, 4.42, 3.54, 4.42, RGBColor(0x39, 0x55, 0x50), 0.8)
text(s, 0.92, 4.55, 2.65, 0.52, "Горизонт: 12 месяцев\nпосле старта", 9.2, RGBColor(0xC9, 0xD7, 0xD3), line_spacing=1.2)

branches = [
    ("01", "ПРОДУКТ", "0 двойных броней", "100% критичных UC · uptime ≥ 99,5%"),
    ("02", "КЛИЕНТЫ", "10 платящих за 12 месяцев", "3 пилотных тенанта · NPS ≥ 40"),
    ("03", "ЭКОНОМИКА", "ARPU ≥ 20 тыс. ₽/мес", "маржа ≥ 70% · окупаемость ≤ 18 мес"),
    ("04", "ОПЕРАЦИИ", "Запуск тенанта за 1 день", "поддержка ≤ 4 ч · изоляция данных"),
]
bx, bw = 4.55, 8.1
bys = [1.98, 3.02, 4.06, 5.10]
bh = 0.86
line(s, 3.83, 3.8, 4.16, 3.8, TEAL, 2.0)
line(s, 4.16, 2.41, 4.16, 5.53, TEAL, 2.0)
for i, (num, head, lead, kpi) in enumerate(branches):
    y = bys[i]
    line(s, 4.16, y + bh / 2, bx, y + bh / 2, TEAL, 2.0)
    rect(s, 4.16 - 0.05, y + bh / 2 - 0.05, 0.1, 0.1, TEAL, shape_type=MSO_SHAPE.OVAL)
    rect(s, bx, y, bw, bh, WHITE, LINE, 0.75)
    text(s, bx + 0.22, y + 0.14, 0.45, 0.26, num, 9, TEAL, bold=True)
    text(s, bx + 0.73, y + 0.12, 1.32, 0.28, head, 9.5, TEAL_DARK, bold=True)
    text(s, bx + 2.02, y + 0.12, 5.65, 0.28, lead, 11.2, INK, bold=True)
    text(s, bx + 2.02, y + 0.47, 5.75, 0.26, kpi, 9.1, MUTED)

line(s, 0.65, 6.22, 12.68, 6.22, LINE, 1.0)
text(s, 0.65, 6.4, 7.4, 0.3, "1 цель  →  4 направления  →  10 KPI  →  109 задач в бэклоге", 10.5, INK, bold=True)
text(s, 8.2, 6.4, 4.45, 0.3, "пилоты → масштабирование", 9.4, MUTED, align=PP_ALIGN.RIGHT)

footer(s, 4)

prs.save(str(OUT))
print(OUT)
