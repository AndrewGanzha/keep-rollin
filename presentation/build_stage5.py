# -*- coding: utf-8 -*-
"""Stage 5: work breakdown, materials and total project cost."""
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


def cell(table, r, c, value, size=8.3, color=INK, bold=False,
         fill=None, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE):
    cl = table.cell(r, c)
    if fill is not None:
        cl.fill.solid()
        cl.fill.fore_color.rgb = fill
    cl.margin_left = Inches(0.06)
    cl.margin_right = Inches(0.06)
    cl.margin_top = Inches(0.02)
    cl.margin_bottom = Inches(0.02)
    cl.vertical_anchor = anchor
    tf = cl.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = 1.0
    r = p.add_run()
    r.text = value
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color


# ============================================================
# SLIDE 12 — WORK TABLE & TOTAL COST
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "05", "Работы и смета")
text(s, 0.65, 0.96, 11.2, 0.6, "Смета: работы — 190 тыс. ₽, юристы — 10 тыс. ₽", 27, INK, bold=True)
text(s, 0.67, 1.55, 11.4, 0.3, "Итог — 200 тыс. ₽. Материалы и сервисы — 0 ₽: бесплатные тарифы и инфраструктура заказчика.", 9.8, MUTED)

rows = [
    ("№", "Работа", "Результат", "Стоимость"),
    ("1", "Аналитика и архитектура", "ТЗ, модель данных, контракт API", "40 000 ₽"),
    ("2", "Дизайн и UI-kit", "Макеты, компоненты, mobile-first", "15 000 ₽"),
    ("3", "Backend: ядро", "Тенанты, auth, каталог, файлы", "40 000 ₽"),
    ("4", "Backend: брони и АКБ", "Календарь, брони, пул АКБ, верификация", "35 000 ₽"),
    ("5", "Frontend: клиент", "Каталог, карточка, календарь, бронь", "35 000 ₽"),
    ("6", "Frontend: админка", "Лоты, верификация, аналитика, уведомления", "15 000 ₽"),
    ("7", "QA и запуск", "Тесты, безопасность, деплой, приёмка", "10 000 ₽"),
    ("", "Итого работы", "", "190 000 ₽"),
    ("8", "Материалы и сервисы", "Хостинг, домен, SSL, email/push — бесплатные тарифы", "0 ₽"),
    ("9", "Юридические услуги", "Оферта, договоры, персональные данные", "10 000 ₽"),
    ("", "ИТОГО", "", "200 000 ₽"),
]

shape = s.shapes.add_table(len(rows), 4, Inches(0.55), Inches(1.95), Inches(8.35), Inches(4.25))
table = shape.table
table.first_row = True
table.horz_banding = False
widths = [0.38, 2.95, 3.77, 1.25]
for i, w in enumerate(widths):
    table.columns[i].width = Inches(w)
for r in range(len(rows)):
    table.rows[r].height = Inches(0.38 if r in (0, 11) else 0.34)

for r, row in enumerate(rows):
    if r == 0:
        for c, val in enumerate(row):
            cell(table, r, c, val, size=7.4, color=LIME, bold=True, fill=INK,
                 align=PP_ALIGN.RIGHT if c == 3 else PP_ALIGN.LEFT)
    elif r == 8:
        table.cell(r, 1).merge(table.cell(r, 2))
        cell(table, r, 0, "", fill=PALE_TEAL)
        cell(table, r, 1, "Итого работы", size=8.4, color=INK, bold=True, fill=PALE_TEAL)
        cell(table, r, 3, "190 000 ₽", size=8.4, color=INK, bold=True, fill=PALE_TEAL, align=PP_ALIGN.RIGHT)
    elif r == 11:
        table.cell(r, 0).merge(table.cell(r, 2))
        cell(table, r, 0, "ИТОГО", size=9.4, color=LIME, bold=True, fill=INK)
        cell(table, r, 3, "200 000 ₽", size=9.4, color=LIME, bold=True, fill=INK, align=PP_ALIGN.RIGHT)
    else:
        fill = WHITE if r % 2 else RGBColor(0xFB, 0xFA, 0xF5)
        for c, val in enumerate(row):
            if c == 3:
                cell(table, r, c, val, size=8.3, color=INK, bold=True, fill=fill, align=PP_ALIGN.RIGHT)
            elif c == 0:
                cell(table, r, c, val, size=7.6, color=TEAL_DARK, bold=True, fill=fill, align=PP_ALIGN.CENTER)
            else:
                cell(table, r, c, val, size=8.2, color=INK2 if c == 1 else MUTED,
                     bold=(c == 1), fill=fill)

# right total card
rect(s, 9.1, 1.95, 3.55, 4.0, INK, None)
label(s, 9.35, 2.15, 3.0, "Итоговая стоимость", LIME, 8.5)
text(s, 9.35, 2.42, 3.0, 0.55, "200 000 ₽", 30, LIME, bold=True)
text(s, 9.35, 3.02, 3.0, 0.25, "4 человека · 8 недель", 8.6, RGBColor(0xC9, 0xD7, 0xD3))
line(s, 9.35, 3.38, 12.4, 3.38, RGBColor(0x33, 0x50, 0x4B), 0.8)

summary = [
    ("Разработка", "190 000 ₽", "95%"),
    ("Юристы", "10 000 ₽", "5%"),
    ("Материалы", "0 ₽", "0%"),
    ("Маркетинг", "0 ₽", "0%"),
]
for i, (head, amount, share) in enumerate(summary):
    y = 3.52 + i * 0.42
    text(s, 9.35, y, 1.5, 0.24, head, 8.5, RGBColor(0xC9, 0xD7, 0xD3))
    text(s, 10.8, y, 1.0, 0.24, amount, 8.5, WHITE, bold=True, align=PP_ALIGN.RIGHT)
    text(s, 11.85, y, 0.55, 0.24, share, 7.4, MUTED, align=PP_ALIGN.RIGHT)

# mini bar
rect(s, 9.35, 5.3, 3.05 * 0.95, 0.18, LIME, None, radius=0.3)
rect(s, 9.35 + 3.05 * 0.95, 5.3, 3.05 * 0.05, 0.18, AMBER, None, radius=0.3)
text(s, 9.35, 5.55, 3.0, 0.3, "Без маркетинга: прямые контакты и пилоты.", 7.4,
     RGBColor(0xC9, 0xD7, 0xD3), line_spacing=1.05)

# reconciliation note
text(s, 0.55, 6.45, 12.15, 0.3,
     "Смета сходится с этапом 4: 190 000 + 10 000 = 200 000 ₽. Материалы — 0 ₽, маркетинг — 0 ₽.",
     8.6, TEAL_DARK, bold=True)

footer(s, 12)

prs.save(str(OUT))
print(OUT)
