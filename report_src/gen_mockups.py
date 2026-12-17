# -*- coding: utf-8 -*-
"""Схематичные экраны клиентского приложения для отчёта (иллюстрации интерфейса)."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

TITLE_BG = (47, 95, 152)
WIN_BG = (244, 246, 249)
TOOL_BG = (233, 237, 242)
BTN = (74, 126, 199)
BTN_H = (58, 104, 170)
HDR = (223, 231, 240)
BORDER = (195, 204, 214)
TEXT = (31, 41, 51)
MUTED = (110, 122, 134)
ZEBRA = (248, 250, 252)
ACCENT = (198, 40, 40)


def f(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, size)


def window(width, height, title):
    img = Image.new("RGB", (width, height), WIN_BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, width - 1, height - 1], outline=(150, 160, 172), width=2)
    d.rectangle([1, 1, width - 2, 30], fill=TITLE_BG)
    d.text((12, 6), title, font=f(14), fill=(255, 255, 255))
    # кнопки окна
    for i, glyph in enumerate("— □ ✕".split(" ")):
        x = width - 110 + i * 34
        d.text((x, 6), glyph, font=f(13), fill=(235, 240, 248))
    return img, d


def button(d, x, y, w, h, label, primary=True, fs=13):
    color = BTN if primary else (255, 255, 255)
    outline = None if primary else BORDER
    d.rounded_rectangle([x, y, x + w, y + h], radius=4,
                        fill=color, outline=outline, width=1)
    tw = d.textlength(label, font=f(fs, primary))
    d.text((x + (w - tw) / 2, y + (h - fs) / 2 - 1), label,
           font=f(fs, primary), fill=(255, 255, 255) if primary else TEXT)


def input_field(d, x, y, w, h, placeholder, value="", fs=13):
    d.rounded_rectangle([x, y, x + w, y + h], radius=3,
                        fill=(255, 255, 255), outline=BORDER, width=1)
    if value:
        d.text((x + 10, y + (h - fs) / 2 - 1), value, font=f(fs), fill=TEXT)
    else:
        d.text((x + 10, y + (h - fs) / 2 - 1), placeholder, font=f(fs), fill=MUTED)


def table(d, x, y, widths, headers, rows, row_h=26, fs=12, highlight=None):
    total = sum(widths)
    # шапка
    d.rectangle([x, y, x + total, y + row_h], fill=HDR, outline=BORDER)
    cx = x
    for w, htxt in zip(widths, headers):
        d.text((cx + 8, y + (row_h - fs) / 2 - 1), htxt, font=f(fs, True), fill=TEXT)
        cx += w
        d.line([cx, y, cx, y + row_h + row_h * len(rows)], fill=BORDER)
    # строки
    for ri, row in enumerate(rows):
        ry = y + row_h * (ri + 1)
        bg = ZEBRA if ri % 2 else (255, 255, 255)
        if highlight is not None and ri == highlight:
            bg = (253, 235, 235)
        d.rectangle([x, ry, x + total, ry + row_h], fill=bg, outline=BORDER)
        cx = x
        for w, cell in zip(widths, row):
            color = ACCENT if (highlight is not None and ri == highlight) else TEXT
            d.text((cx + 8, ry + (row_h - fs) / 2 - 1), str(cell), font=f(fs), fill=color)
            cx += w
    return y + row_h * (len(rows) + 1)


# ------------------------------------------------------------------ Рисунок 7
def fig_login():
    W, H = 1000, 640
    img, d = window(W, H, "Система учета стройматериалов — вход")
    # фон-«десктоп»
    d.rectangle([2, 31, W - 3, H - 3], fill=(225, 232, 240))
    # карточка
    cx, cy, cw, ch = W // 2 - 230, 110, 460, 420
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=8,
                        fill=(255, 255, 255), outline=BORDER, width=1)
    d.rounded_rectangle([cx, cy, cx + cw, cy + 86], radius=8, fill=TITLE_BG)
    d.rectangle([cx, cy + 60, cx + cw, cy + 86], fill=TITLE_BG)
    tw = d.textlength("СТРОЙМАТЕРИАЛЫ", font=f(24, True))
    d.text((cx + (cw - tw) / 2, cy + 16), "СТРОЙМАТЕРИАЛЫ", font=f(24, True),
           fill=(255, 255, 255))
    sub = "Автоматизированный учет товаров и складов"
    tw = d.textlength(sub, font=f(13))
    d.text((cx + (cw - tw) / 2, cy + 54), sub, font=f(13), fill=(208, 222, 240))

    labels = [("Логин", "admin"), ("Пароль", "••••••••")]
    fy = cy + 130
    for lab, val in labels:
        d.text((cx + 45, fy), lab, font=f(13), fill=TEXT)
        input_field(d, cx + 45, fy + 22, cw - 90, 38, "", value=val)
        fy += 86
    button(d, cx + 45, fy + 6, cw - 90, 44, "Войти в систему")
    hint = "Забыли пароль? Обратитесь к администратору БД"
    tw = d.textlength(hint, font=f(11))
    d.text((cx + (cw - tw) / 2, fy + 64), hint, font=f(11), fill=MUTED)
    foot = "ООО ТД «СтройМатериалы» · версия 1.0"
    tw = d.textlength(foot, font=f(11))
    d.text(((W - tw) / 2, H - 34), foot, font=f(11), fill=MUTED)
    img.save(os.path.join(OUT, "fig07_login.png"))


# ------------------------------------------------------------------ Рисунок 8
def fig_main():
    W, H = 1200, 740
    img, d = window(W, H, "Система учета стройматериалов — главное окно")
    # меню
    d.rectangle([2, 31, W - 3, 63], fill=(252, 253, 255), outline=BORDER)
    items = ["Товары", "Склады", "Поставщики", "Накладные", "Отчеты", "Пользователи"]
    mx = 16
    for i, it in enumerate(items):
        tw = d.textlength(it, font=f(13, i == 0))
        if i == 0:
            d.rounded_rectangle([mx - 8, 35, mx + tw + 8, 59], radius=4, fill=(222, 233, 247))
        d.text((mx, 39), it, font=f(13, i == 0), fill=TEXT)
        mx += tw + 34
    user = "Петров П. П. · администратор"
    tw = d.textlength(user, font=f(12))
    d.text((W - tw - 20, 39), user, font=f(12), fill=MUTED)

    # карточки-показатели
    cards = [("Товаров в справочнике", "1 284"), ("Складов", "2"),
             ("Поставщиков", "5"), ("Накладных за месяц", "46")]
    cw, gap = 270, 24
    total_w = cw * 4 + gap * 3
    x0 = (W - total_w) // 2
    for i, (lab, val) in enumerate(cards):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle([x, 90, x + cw, 190], radius=6,
                            fill=(255, 255, 255), outline=BORDER)
        d.rectangle([x, 90, x + 6, 190], fill=BTN)
        d.text((x + 22, 112), lab, font=f(13), fill=MUTED)
        d.text((x + 22, 140), val, font=f(30, True), fill=TITLE_BG)

    # последние накладные
    d.text((x0, 222), "Последние накладные", font=f(15, True), fill=TEXT)
    headers = ["Номер", "Дата", "Тип", "Контрагент", "Сумма, ₽"]
    widths = [140, 130, 150, 400, 200]
    rows = [
        ["ПТ-0004", "14.12.2026", "Приход", "ООО «ЛесСнаб»", "129 000,00"],
        ["РН-0002", "12.12.2026", "Расход", "ООО «СтройТорг»", "81 500,00"],
        ["ПТ-0003", "11.12.2026", "Приход", "ООО «МеталлПром»", "193 200,00"],
        ["РН-0001", "10.12.2026", "Расход", "ООО «СтройТорг»", "44 400,00"],
        ["ПТ-0002", "09.12.2026", "Приход", "ООО «СтройТорг»", "161 400,00"],
    ]
    table(d, x0, 250, widths, headers, rows, row_h=30, fs=13)

    # статус-бар
    d.rectangle([2, H - 34, W - 3, H - 3], fill=TOOL_BG, outline=BORDER)
    d.text((14, H - 27), "База данных: building_materials (MySQL 8.0) · соединение установлено",
           font=f(12), fill=MUTED)
    img.save(os.path.join(OUT, "fig08_main.png"))


# ------------------------------------------------------------------ Рисунок 9
def fig_products():
    W, H = 1240, 760
    img, d = window(W, H, "Система учета стройматериалов — товары")
    d.rectangle([2, 31, W - 3, 67], fill=TOOL_BG, outline=BORDER)
    bx = 14
    for lab in ["＋ Добавить", "✎ Редактировать", "✕ Удалить", "⟳ Обновить"]:
        button(d, bx, 38, 150, 26, lab, primary=False, fs=12)
        bx += 164
    input_field(d, W - 330, 38, 316, 26, "Поиск по названию или артикулу…")

    headers = ["Артикул", "Наименование", "Категория", "Ед.", "Цена, ₽", "Остаток"]
    widths = [110, 430, 250, 80, 130, 120]
    rows = [
        ["ЦМ-001", "Цемент ЦЕМ I 42,5Н, мешок 50 кг", "Цемент и сухие смеси", "мешок", "420,00", "760"],
        ["ЦМ-002", "Сухая смесь кладочная «Мастер», 25 кг", "Цемент и сухие смеси", "мешок", "310,00", "355"],
        ["ЦМ-003", "Штукатурка гипсовая «Ротбанд», 30 кг", "Цемент и сухие смеси", "мешок", "690,00", "180"],
        ["КР-001", "Кирпич керамический рядовой М-150", "Кирпич и блоки", "шт", "19,50", "9 900"],
        ["КР-002", "Блок газобетонный D400 600×250×375 мм", "Кирпич и блоки", "шт", "108,00", "950"],
        ["ЛС-001", "Доска обрезная хвоя 25×150×6000 мм", "Лес и пиломатериалы", "шт", "760,00", "480"],
        ["ЛС-003", "Фанера влагостойкая 1220×2440×12 мм", "Лес и пиломатериалы", "лист", "1 450,00", "140"],
        ["КВ-001", "Профнастил оцинкованный С8, 0,5 мм", "Кровля и изоляция", "лист", "1 120,00", "260"],
        ["ГК-001", "Гипсокартон влагостойкий 2500×1200×12,5 мм", "Гипсокартон и профили", "лист", "620,00", "380"],
        ["МТ-001", "Саморез по дереву 4,2×75 мм, 200 шт", "Крепеж и метизы", "упак", "350,00", "150"],
    ]
    table(d, 14, 84, widths, headers, rows, row_h=30, fs=12)
    d.rectangle([2, H - 34, W - 3, H - 3], fill=TOOL_BG, outline=BORDER)
    d.text((14, H - 27), "Записей: 15 · выбрано: КР-001 · склад: Основной склад",
           font=f(12), fill=MUTED)
    img.save(os.path.join(OUT, "fig09_products.png"))


# ------------------------------------------------------------------ Рисунок 10
def fig_report():
    W, H = 1240, 740
    img, d = window(W, H, "Система учета стройматериалов — отчет «Остатки товаров»")
    # фильтры
    d.rectangle([2, 31, W - 3, 100], fill=(250, 251, 253), outline=BORDER)
    d.text((16, 42), "Отчет об остатках товаров на складах", font=f(16, True), fill=TEXT)
    d.text((16, 72), "Склад:", font=f(12), fill=TEXT)
    input_field(d, 78, 66, 240, 26, "", value="Основной склад  ▼")
    d.text((340, 72), "Категория:", font=f(12), fill=TEXT)
    input_field(d, 428, 66, 260, 26, "", value="Все категории  ▼")
    button(d, W - 350, 62, 160, 32, "Сформировать")
    button(d, W - 176, 62, 76, 32, "В Excel", primary=False)
    button(d, W - 92, 62, 76, 32, "В PDF", primary=False)

    headers = ["Артикул", "Наименование", "Склад", "Остаток", "Ед.", "Цена, ₽", "Сумма, ₽"]
    widths = [110, 400, 190, 110, 80, 120, 150]
    rows = [
        ["ЦМ-001", "Цемент ЦЕМ I 42,5Н, мешок 50 кг", "Основной склад", "640", "мешок", "420,00", "268 800,00"],
        ["КР-001", "Кирпич керамический рядовой М-150", "Основной склад", "8 400", "шт", "19,50", "163 800,00"],
        ["КР-001", "Кирпич керамический рядовой М-150", "Склад №2", "1 500", "шт", "19,50", "29 250,00"],
        ["ЛС-001", "Доска обрезная хвоя 25×150×6000 мм", "Основной склад", "420", "шт", "760,00", "319 200,00"],
        ["ГК-001", "Гипсокартон влагостойкий 2500×1200×12,5 мм", "Основной склад", "300", "лист", "620,00", "186 000,00"],
        ["МТ-001", "Саморез по дереву 4,2×75 мм, 200 шт", "Основной склад", "55", "упак", "350,00", "19 250,00"],
        ["МТ-003", "Анкер клиновой М10×100 мм", "Основной склад", "1 200", "шт", "55,00", "66 000,00"],
    ]
    end_y = table(d, 14, 116, widths, headers, rows, row_h=30, fs=12, highlight=5)
    d.text((16, end_y + 14), "Итого по отчету: 7 позиций · стоимость остатка: 1 052 300,00 ₽",
           font=f(13, True), fill=TEXT)
    d.text((16, end_y + 42), "Красным выделены позиции с остатком ниже минимального.",
           font=f(12), fill=ACCENT)
    d.rectangle([2, H - 34, W - 3, H - 3], fill=TOOL_BG, outline=BORDER)
    d.text((14, H - 27), "Сформировано: 17.12.2026, 14:35 · пользователь: manager1",
           font=f(12), fill=MUTED)
    img.save(os.path.join(OUT, "fig10_report.png"))


if __name__ == "__main__":
    fig_login()
    fig_main()
    fig_products()
    fig_report()
    print("mockups saved")
