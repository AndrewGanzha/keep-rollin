# -*- coding: utf-8 -*-
"""Stage 2: Business Model Canvas + PESTEL + SWOT.

Opens the stage 1 deck and appends three slides.
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR

HERE = Path(__file__).parent
SRC = HERE / "Keep_Rollin_Stage1_Initiation.pptx"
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
# SLIDE 5 — BUSINESS MODEL CANVAS (3 contours, 9 blocks)
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "02", "Бизнес-модель · 9 блоков")
text(s, 0.65, 0.96, 10.9, 0.6, "9 блоков — три простых контура", 28, INK, bold=True)
text(s, 0.67, 1.55, 10.6, 0.3, "Создаём → доставляем → зарабатываем. Без сложных схем и лишних деталей.", 10.5, MUTED)


def bmc_block(x, y, w, h, head, body, dark=False, accent=TEAL_DARK, body_size=10.2):
    rect(s, x, y, w, h, INK if dark else WHITE, None if dark else LINE, 0.8)
    text(s, x + 0.17, y + 0.12, w - 0.3, 0.25, head, 7.8,
         LIME if dark else accent, bold=True)
    text(s, x + 0.17, y + 0.43, w - 0.3, h - 0.48, body,
         body_size if not dark else 10.0,
         RGBColor(0xD7, 0xE2, 0xDE) if dark else INK2,
         line_spacing=1.08)


cols = [
    ("01", "СОЗДАЁМ", "команда, код, партнёры", TEAL, [
        ("КЛЮЧЕВЫЕ ПАРТНЁРЫ", "Прокаты-тенанты\nХостинг, платежи, SMS"),
        ("КЛЮЧЕВЫЕ ВИДЫ ДЕЯТЕЛЬНОСТИ", "Разработка и поддержка\nОнбординг и продажи"),
        ("КЛЮЧЕВЫЕ РЕСУРСЫ", "Код и контракт\nКоманда 4 человека"),
    ]),
    ("02", "ДОСТАВЛЯЕМ", "сегмент, ценность, каналы", TEAL_DARK, [
        ("ЦЕННОСТНОЕ ПРЕДЛОЖЕНИЕ", "Один контур вместо Excel\nКалендарь + АКБ + верификация"),
        ("ПОТРЕБИТЕЛЬСКИЕ СЕГМЕНТЫ", "Прокаты с парком 30–100\nЭлектробайки и АКБ"),
        ("КАНАЛЫ", "Прямые продажи\nПартнёры и кейсы"),
    ]),
    ("03", "ЗАРАБАТЫВАЕМ", "удержание, затраты, выручка", AMBER, [
        ("ОТНОШЕНИЯ С КЛИЕНТАМИ", "Личный менеджер\nПоддержка ≤ 4 ч"),
        ("СТРУКТУРА ИЗДЕРЖЕК", "ФОТ команды\nХостинг, домен, SMS\nЮрист: оферта, договоры"),
        ("ПОТОКИ ДОХОДОВ", "Подписка 20–30 тыс. ₽/мес\nОнбординг 50 тыс. ₽"),
    ]),
]

for i, (num, head, sub, color, blocks) in enumerate(cols):
    x = 0.55 + i * 4.08
    w = 3.9
    text(s, x, 1.92, 0.42, 0.28, num, 9.5, color, bold=True)
    text(s, x + 0.44, 1.9, 3.1, 0.3, head, 12.2, INK, bold=True)
    text(s, x + 0.44, 2.18, 3.1, 0.26, sub, 8.4, MUTED)
    line(s, x, 2.46, x + w, 2.46, color, 1.6)
    for j, (blk_label, body) in enumerate(blocks):
        y = 2.58 + j * 1.08
        dark = head == "ДОСТАВЛЯЕМ" and j == 0
        body_size = 9.1 if blk_label == "СТРУКТУРА ИЗДЕРЖЕК" else 10.2
        bmc_block(x, y, w, 0.98, blk_label, body, dark=dark, accent=color,
                  body_size=body_size)

rect(s, 0.55, 6.02, 12.06, 0.66, INK, None)
text(s, 0.8, 6.16, 1.0, 0.26, "СУТЬ", 8.2, LIME, bold=True)
text(s, 1.55, 6.15, 10.8, 0.34,
     "Один продукт — много прокатов. Основа выручки — подписка.",
     9.6, WHITE, bold=True)

footer(s, 5)

# ============================================================
# SLIDE 6 — PESTEL
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "02.1", "PESTEL · внешняя среда")
text(s, 0.65, 0.96, 10.4, 0.6, "PESTEL: спрос создаёт доставка, а не прогулки", 28, INK, bold=True)
text(s, 0.67, 1.55, 9.8, 0.3, "Электробайки и самокаты берут в аренду для работы в доставке, а не для прогулок.", 10.5, MUTED)

pestel = [
    ("P", "ПОЛИТИКА", TEAL,
     "Регулирование микромобильности, курьерской доставки и 152-ФЗ.",
     "Правила ужесточаются, но спрос на доставку устойчив."),
    ("E", "ЭКОНОМИКА", CORAL,
     "Дорогие кредиты и техника; доставка считает себестоимость заказа.",
     "Аренда техники снижает порог входа курьера."),
    ("S", "СОЦИУМ", TEAL,
     "Рост курьерской занятости: транспорт нужен на смену, без покупки.",
     "Готовность платить за аренду растёт."),
    ("T", "ТЕХНОЛОГИИ", TEAL,
     "PWA, web push, open API и облака доступны малой команде.",
     "Запуск без нативных приложений и крупного CAPEX."),
    ("E", "ЭКОЛОГИЯ", TEAL,
     "Электробайк в доставке — зелёная альтернатива авто на последней миле.",
     "Аргумент для городов, вузов и корпораций."),
    ("L", "ПРАВО", AMBER,
     "Паспортные данные курьеров, оферта, согласия и хранение документов.",
     "Нужны встроенная верификация и аудит."),
]
for i, (letter, head, color, body, impact) in enumerate(pestel):
    col = i % 3
    row = i // 3
    x = 0.55 + col * 4.14
    y = 1.98 + row * 1.98
    rect(s, x, y, 3.92, 1.8, WHITE, LINE, 0.8)
    rect(s, x, y, 3.92, 0.07, color, None, radius=0.3)
    text(s, x + 0.18, y + 0.2, 0.45, 0.38, letter, 21, color, bold=True)
    text(s, x + 0.66, y + 0.21, 3.0, 0.26, head, 9.3, INK, bold=True)
    text(s, x + 0.66, y + 0.54, 3.02, 0.52, body, 8.6, MUTED, line_spacing=1.06)
    text(s, x + 0.18, y + 1.2, 3.55, 0.42, "→ " + impact, 8.1, color, bold=True, line_spacing=1.03)

rect(s, 0.55, 6.05, 12.23, 0.56, INK, None)
text(s, 0.8, 6.19, 11.7, 0.3,
     "Вывод: главный драйвер спроса — доставка. Среда благоприятна; ограничения — платёжеспособность прокатов и требования к данным.",
     8.7, WHITE, bold=True)

footer(s, 6)

# ============================================================
# SLIDE 7 — SWOT
# ============================================================
s = prs.slides.add_slide(BLANK)
bg(s)
top_rule(s, "02.1", "SWOT · позиция проекта")
text(s, 0.65, 0.96, 10.4, 0.6, "SWOT: где сильны и что проверить", 28, INK, bold=True)
text(s, 0.67, 1.55, 9.6, 0.3, "Внутренние факторы — вверху, внешние — внизу. Главный риск — готовность платить.", 10.5, MUTED)

swot = [
    ("S", "СИЛЬНЫЕ СТОРОНЫ", TEAL,
     ["Фиксированная смета и срок — 200 тыс. ₽ и 8 недель",
      "Календарь + пул АКБ + верификация в одном контуре",
      "Mobile-first PWA без нативных приложений",
      "Мультитенантность: один код на многих операторов"]),
    ("W", "СЛАБЫЕ СТОРОНЫ", CORAL,
     ["Нет платящих клиентов и подтверждённого спроса",
      "Узкий фокус: электробайки и АКБ",
      "Сильная зависимость от малой команды",
      "Бренд пока неизвестен рынку"]),
    ("O", "ВОЗМОЖНОСТИ", TEAL_DARK,
     ["Рост микромобильности и короткой аренды",
      "Прокаты уходят от Excel и звонков",
      "Мало локальных решений с пулом АКБ",
      "Партнёрства с прокатами и сервисами"]),
    ("T", "УГРОЗЫ", AMBER,
     ["Крупные CRM и агрегаторы могут добавить модуль",
      "Низкая готовность платить за SaaS",
      "Ужесточение требований к персональным данным",
      "Зависимость от хостинга и email/push-сервисов"]),
]
for i, (letter, head, color, items) in enumerate(swot):
    col = i % 2
    row = i // 2
    x = 0.55 + col * 6.1
    y = 1.95 + row * 2.13
    rect(s, x, y, 6.0, 2.04, WHITE, LINE, 0.8)
    rect(s, x, y, 0.1, 2.04, color, None, radius=0.3)
    text(s, x + 0.25, y + 0.12, 0.4, 0.34, letter, 19, color, bold=True)
    text(s, x + 0.65, y + 0.16, 4.9, 0.28, head, 9.4, INK, bold=True)
    text(s, x + 0.25, y + 0.55, 5.45, 1.35,
         "\n".join("• " + it for it in items), 9.1, MUTED, line_spacing=1.12, space_after=3.0)

rect(s, 0.55, 6.28, 12.23, 0.6, INK, None)
text(s, 0.8, 6.42, 11.7, 0.3,
     "Вывод: преимущество — скорость и глубина вертикали. Главный риск — готовность платить; снимаем пилотом и CustDev.",
     8.6, WHITE, bold=True)

footer(s, 7)

prs.save(str(OUT))
print(OUT)
