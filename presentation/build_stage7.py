# -*- coding: utf-8 -*-
"""Stage 7: payback, NPV, ROI and scenarios."""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_MARKER_STYLE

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
# SLIDE 14 — ECONOMIC EFFICIENCY
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "07", "Экономическая эффективность")
text(s, 0.65, 0.96, 11.2, 0.6, "Окупаемость: 12 месяцев, NPV 575 тыс. ₽", 27, INK, bold=True)
text(s, 0.67, 1.55, 11.4, 0.3, "Базовый сценарий: 10 платящих тенантов к 12-му месяцу, ARPU 20 тыс. ₽, без маркетинга.", 9.8, MUTED)

# KPI cards
kpis = [
    ("12 мес.", "простой срок окупаемости", WHITE, INK, LINE),
    ("575 тыс. ₽", "NPV за 24 месяца, ставка 20%", INK, LIME, None),
    ("399%", "ROI за 24 месяца", WHITE, INK, LINE),
]
for i, (big, small, fill, big_col, ln) in enumerate(kpis):
    x = 0.55 + i * 4.08
    rect(s, x, 1.95, 3.9, 1.12, fill, ln, 0.8)
    text(s, x + 0.24, 2.1, 3.4, 0.48, big, 23, big_col, bold=True)
    text(s, x + 0.24, 2.62, 3.4, 0.26, small, 8.2,
         RGBColor(0xC9, 0xD7, 0xD3) if i == 1 else MUTED)

# chart
chart_data = CategoryChartData()
chart_data.categories = [str(i) for i in range(13)]
chart_data.add_series(
    "Накопленный поток",
    (-200, -200, -200, -231, -248, -300, -254, -278, -253, -165, -98, -17, 78),
)
gf = s.shapes.add_chart(
    XL_CHART_TYPE.LINE_MARKERS,
    Inches(0.55), Inches(3.24), Inches(7.95), Inches(2.78),
    chart_data,
)
chart = gf.chart
chart.has_legend = False
chart.has_title = True
chart.chart_title.text_frame.text = "Накопленный денежный поток, тыс. ₽"
chart.font.name = FONT
chart.font.size = Pt(8.5)
chart.font.color.rgb = MUTED
chart.chart_title.text_frame.paragraphs[0].font.size = Pt(9.5)
chart.chart_title.text_frame.paragraphs[0].font.bold = False
chart.chart_title.text_frame.paragraphs[0].font.color.rgb = MUTED

plot = chart.plots[0]
plot.has_data_labels = False
series = plot.series[0]
series.smooth = False
series.format.line.color.rgb = TEAL
series.format.line.width = Pt(3.0)
series.marker.style = XL_MARKER_STYLE.CIRCLE
series.marker.size = 5
series.marker.format.fill.solid()
series.marker.format.fill.fore_color.rgb = LIME
series.marker.format.line.color.rgb = TEAL

va = chart.value_axis
va.minimum_scale = -320
va.maximum_scale = 120
va.major_unit = 80
va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = LINE
va.major_gridlines.format.line.width = Pt(0.5)
va.format.line.color.rgb = LINE
va.tick_labels.font.name = FONT
va.tick_labels.font.size = Pt(8)
va.tick_labels.font.color.rgb = MUTED
va.tick_labels.number_format = "0"
va.tick_labels.number_format_is_linked = False

ca = chart.category_axis
ca.has_major_gridlines = False
ca.format.line.color.rgb = LINE
ca.tick_labels.font.name = FONT
ca.tick_labels.font.size = Pt(8)
ca.tick_labels.font.color.rgb = MUTED

# scenarios
rect(s, 8.7, 3.24, 3.98, 2.78, WHITE, LINE, 0.8)
text(s, 8.95, 3.42, 3.5, 0.25, "СЦЕНАРИИ", 8.5, TEAL_DARK, bold=True)
text(s, 8.95, 3.7, 1.4, 0.2, "Тенанты", 6.8, MUTED, bold=True)
text(s, 10.15, 3.7, 1.0, 0.2, "Срок", 6.8, MUTED, bold=True)
text(s, 11.15, 3.7, 1.2, 0.2, "NPV", 6.8, MUTED, bold=True, align=PP_ALIGN.RIGHT)

scenarios = [
    ("7", "20 мес", "9 тыс. ₽", False),
    ("10", "12 мес", "575 тыс. ₽", True),
    ("14", "8 мес", "2,1 млн ₽", False),
]
for i, (tenants, payback, npv, active) in enumerate(scenarios):
    y = 3.98 + i * 0.5
    if active:
        rect(s, 8.9, y - 0.04, 3.55, 0.42, PALE_TEAL, None, radius=0.2)
    text(s, 8.95, y, 0.4, 0.24, tenants, 9.2, INK, bold=True)
    text(s, 10.1, y, 1.0, 0.24, payback, 8.8, INK if active else MUTED, bold=active)
    text(s, 11.05, y, 1.3, 0.24, npv, 8.8, TEAL_DARK if active else MUTED,
         bold=active, align=PP_ALIGN.RIGHT)
text(s, 8.95, 5.55, 3.55, 0.35, "Базовый выделен. Оптимистичный — ARPU 25 тыс. ₽.", 6.9, MUTED, line_spacing=1.05)

# assumptions and conclusion
text(s, 0.55, 6.1, 12.1, 0.24,
     "Допущения: ARPU 20 тыс. ₽ · онбординг 50 тыс. ₽ · маржа 70% · постоянные расходы 80 тыс. ₽/мес.",
     7.9, MUTED)

rect(s, 0.55, 6.42, 12.13, 0.5, INK, None)
text(s, 0.8, 6.54, 11.8, 0.26,
     "Вывод: базовый сценарий окупается за 12 месяцев; запас до порога 18 месяцев — 6 месяцев.",
     8.8, WHITE, bold=True)

footer(s, 14)

prs.save(str(OUT))
print(OUT)
