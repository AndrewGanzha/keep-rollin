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


# ---------- economic model (single source of truth for slide 14) ----------
INVESTMENT = 200.0          # тыс. ₽, собственные средства
ARPU = 20.0                 # тыс. ₽/мес
ONBOARDING = 50.0           # тыс. ₽ за нового тенанта
MARGIN = 0.70
FIXED = 80.0                # тыс. ₽/мес с 3-го месяца
DISCOUNT = 0.20             # годовая ставка
HORIZON = 24                # месяцев


def fmt_ru(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


def economics(ramp, arpu=ARPU, onboarding=ONBOARDING, margin=MARGIN,
              fixed=FIXED, investment=INVESTMENT, horizon=HORIZON):
    """Return monthly flows, cumulative flow, simple payback, NPV and ROI.

    ramp — число платящих тенантов на конец месяцев 3..12 (10 значений).
    Месяцы 1–2 — разработка, операционный поток равен нулю.
    """
    tenants = [0, 0, 0] + list(ramp)
    flows = [-investment]
    cumulative = [-investment]
    for month in range(1, horizon + 1):
        if month < 3:
            count, new = 0, 0
        elif month <= 12:
            count, new = tenants[month], tenants[month] - tenants[month - 1]
        else:
            count, new = tenants[12], 0
        flow = (count * arpu + new * onboarding) * margin - fixed if month >= 3 else 0
        flows.append(flow)
        cumulative.append(cumulative[-1] + flow)

    payback = None
    for month in range(1, horizon + 1):
        if cumulative[month] >= 0 > cumulative[month - 1]:
            payback = month - 1 + (-cumulative[month - 1]) / flows[month]
            break

    monthly_rate = (1 + DISCOUNT) ** (1 / 12) - 1
    npv = sum(flow / (1 + monthly_rate) ** month for month, flow in enumerate(flows))
    total_operating = sum(flows[1:])
    roi = (total_operating - investment) / investment * 100
    return {
        "flows": flows,
        "cumulative": cumulative,
        "payback": payback,
        "npv": npv,
        "roi": roi,
    }


BASE = economics([1, 2, 2, 4, 4, 5, 7, 8, 9, 10])
SCENARIOS = [
    ("7", economics([1, 2, 3, 4, 4, 5, 6, 6, 6, 7]), False),
    ("10", BASE, True),
    ("14", economics([1, 3, 3, 6, 6, 7, 10, 11, 13, 14], arpu=25.0), False),
]


def scenario_payback(value):
    return "> 24 мес" if value is None else f"{fmt_ru(value, 1)} мес"


def scenario_npv(value):
    if value >= 1000:
        return f"{fmt_ru(value / 1000, 1)} млн ₽"
    if value >= 100:
        return f"{fmt_ru(value, 0)} тыс. ₽"
    return f"{fmt_ru(value, 1)} тыс. ₽"


# ============================================================
# SLIDE 14 — ECONOMIC EFFICIENCY
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "07", "Экономическая эффективность")
text(s, 0.65, 0.96, 11.2, 0.6,
     f"Окупаемость: {fmt_ru(BASE['payback'], 1)} месяца, NPV {fmt_ru(BASE['npv'], 0)} тыс. ₽",
     27, INK, bold=True)
text(s, 0.67, 1.55, 11.4, 0.3, "Базовый сценарий: 10 платящих тенантов к 12-му месяцу, ARPU 20 тыс. ₽, без маркетинга.", 9.8, MUTED)

# KPI cards
kpis = [
    (f"{fmt_ru(BASE['payback'], 1)} мес.", "простой срок окупаемости", WHITE, INK, LINE),
    (f"{fmt_ru(BASE['npv'], 0)} тыс. ₽", "NPV за 24 месяца, ставка 20%", INK, LIME, None),
    (f"{fmt_ru(BASE['roi'], 0)}%", "ROI за 24 месяца, без дисконтирования", WHITE, INK, LINE),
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
    tuple(round(value, 1) for value in BASE["cumulative"][:13]),
)
gf = s.shapes.add_chart(
    XL_CHART_TYPE.LINE_MARKERS,
    Inches(0.55), Inches(3.24), Inches(7.95), Inches(2.78),
    chart_data,
)
chart = gf.chart
chart.has_legend = False
chart.has_title = True
chart.chart_title.text_frame.text = "Накопленный денежный поток, тыс. ₽ (месяц от старта)"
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
    (tenants, scenario_payback(result["payback"]), scenario_npv(result["npv"]), active)
    for tenants, result, active in SCENARIOS
]
for i, (tenants, payback, npv, active) in enumerate(scenarios):
    y = 3.98 + i * 0.5
    if active:
        rect(s, 8.9, y - 0.04, 3.55, 0.42, PALE_TEAL, None, radius=0.2)
    text(s, 8.95, y, 0.4, 0.24, tenants, 9.2, INK, bold=True)
    text(s, 10.1, y, 1.0, 0.24, payback, 8.8, INK if active else MUTED, bold=active)
    text(s, 11.05, y, 1.3, 0.24, npv, 8.8, TEAL_DARK if active else MUTED,
         bold=active, align=PP_ALIGN.RIGHT)
text(s, 8.95, 5.55, 3.55, 0.35,
     "Базовый выделен. Пессимистичный — 7; оптимистичный — 14 тенантов, ARPU 25 тыс. ₽.",
     6.9, MUTED, line_spacing=1.05)

# assumptions and conclusion
text(s, 0.55, 6.1, 12.1, 0.24,
     "Допущения: ARPU 20 тыс. ₽ · онбординг 50 тыс. ₽ · маржа 70% · постоянные расходы 80 тыс. ₽/мес с 3-го месяца.",
     7.9, MUTED)

rect(s, 0.55, 6.42, 12.13, 0.5, INK, None)
text(s, 0.8, 6.54, 11.8, 0.26,
     f"Вывод: базовый сценарий окупается за {fmt_ru(BASE['payback'], 1)} месяца; запас до порога 18 месяцев — {fmt_ru(18 - BASE['payback'], 1)} мес.",
     8.8, WHITE, bold=True)

footer(s, 14)
s.notes_slide.notes_text_frame.text = (
    "Модель: −200 тыс. ₽ на старте (собственные средства). Месяцы 1–2 — разработка без операционного потока. "
    "С месяца 3: ARPU 20 тыс. ₽, онбординг 50 тыс. ₽ за нового тенанта, маржа 70%, постоянные расходы 80 тыс. ₽/мес. "
    "Набор тенантов на конец месяцев 3–12: 1, 2, 2, 4, 4, 5, 7, 8, 9, 10. После 12-го месяца — 10 тенантов и поток 60 тыс. ₽/мес. "
    "Простая окупаемость — момент, когда накопленный поток становится неотрицательным (внутри месяца интерполируется). "
    "NPV — 24 месяца, ставка 20% годовых (эффективная месячная). ROI — (операционный поток за 24 месяца − 200) / 200. "
    "Сценарии: пессимистичный — 7 тенантов (1, 2, 3, 4, 4, 5, 6, 6, 6, 7), ARPU 20 тыс. ₽; "
    "оптимистичный — 14 тенантов (1, 3, 3, 6, 6, 7, 10, 11, 13, 14), ARPU 25 тыс. ₽."
)

prs.save(str(OUT))
print(OUT)
