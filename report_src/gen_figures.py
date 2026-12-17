# -*- coding: utf-8 -*-
"""Генерация рисунков для отчёта ПМ.11 (БД «Учет стройматериалов»)."""
import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Ellipse

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 9,
    "savefig.dpi": 200,
})

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)

EC = "#1f1f1f"


def new_ax(w=10, h=6.5, xlim=None, ylim=None):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*(xlim or (0, 14)))
    ax.set_ylim(*(ylim or (0, 9)))
    ax.axis("off")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig, ax


def box(ax, cx, cy, w, h, text, fs=9, fc="white", ec=EC, lw=1.2, bold=False, rounding=0.06):
    style = f"round,pad=0.01,rounding_size={rounding}" if rounding else "square,pad=0.01"
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle=style, fc=fc, ec=ec, lw=lw, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, zorder=4,
            linespacing=1.3, fontweight="bold" if bold else "normal")


def diamond(ax, cx, cy, w, h, text, fs=8):
    pts = [(cx - w / 2, cy), (cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2)]
    ax.add_patch(Polygon(pts, fc="white", ec=EC, lw=1.1, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, zorder=4, linespacing=1.2)


def oval(ax, cx, cy, w, h, text, fs=7.5):
    ax.add_patch(Ellipse((cx, cy), w, h, fc="white", ec=EC, lw=1.0, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, zorder=4)


def line(ax, pts, lw=1.1, ls="-", color=EC, z=1):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, lw=lw, ls=ls, color=color, zorder=z,
            solid_capstyle="round")


def elbow(ax, p1, p2, mid=None, **kw):
    """Ортогональная связь: p1 -> (mid-точка) -> p2."""
    if mid is None:
        mid = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
    line(ax, [p1, mid, p2], **kw)


def crow(ax, p_edge, p_other, size=0.3, one=False):
    """Связь «воронья лапка»: p_edge — у сущности (множественная сторона)."""
    import math
    dx, dy = p_edge[0] - p_other[0], p_edge[1] - p_other[1]
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    px, py = -uy, ux
    if one:
        # сторона «один»: перпендикулярная засечка
        t = (p_edge[0] - p_other[0]) * ux + (p_edge[1] - p_other[1]) * uy
        tick_base = (p_edge[0] - ux * 0.28, p_edge[1] - uy * 0.28)
        line(ax, [(tick_base[0] - px * 0.16, tick_base[1] - py * 0.16),
                  (tick_base[0] + px * 0.16, tick_base[1] + py * 0.16)], lw=1.1)
        line(ax, [p_other, p_edge], lw=1.1)
        return
    fork = (p_edge[0] - ux * size, p_edge[1] - uy * size)
    line(ax, [p_other, fork], lw=1.1)
    line(ax, [fork, p_edge], lw=1.1)
    line(ax, [fork, (p_edge[0] + px * 0.18, p_edge[1] + py * 0.18)], lw=1.1)
    line(ax, [fork, (p_edge[0] - px * 0.18, p_edge[1] - py * 0.18)], lw=1.1)


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    print("saved", path)


# ---------------------------------------------------------------- Рисунок 1
def fig_org():
    fig, ax = new_ax(10, 5.6, (0, 14.7), (0, 8))
    w, h = 3.1, 0.85
    top = (7, 7.2)
    box(ax, *top, w, h, "Генеральный директор", fs=10, bold=True, fc="#e8eef7")
    l2 = [(1.9, 4.9), (5.6, 4.9), (9.3, 4.9), (12.6, 4.9)]
    names2 = ["Заместитель\nпо коммерции", "Начальник склада", "Администратор\nбазы данных",
              "Главный бухгалтер"]
    for (x, y), n in zip(l2, names2):
        box(ax, x, y, 3.0, 1.0, n, fs=9)
        elbow(ax, (top[0], top[1] - h / 2), (x, y + 0.5), mid=(x, 6.0))
    l3 = [(1.9, 2.4), (5.6, 2.4), (12.6, 2.4)]
    names3 = ["Менеджеры по продажам\n(4 человека)", "Кладовщики\n(2 человека)",
              "Бухгалтеры по\nучету ТМЦ"]
    for (x, y), n in zip(l3, names3):
        box(ax, x, y, 3.0, 1.0, n, fs=9)
        parent_x = x
        elbow(ax, (parent_x, 4.9 - 0.5), (x, y + 0.5), mid=(x, 3.6))
    box(ax, 9.3, 2.4, 3.0, 1.0, "Операторы ввода\nданных", fs=9)
    elbow(ax, (9.3, 4.4), (9.3, 2.9), mid=(9.3, 3.6))
    save(fig, "fig01_org.png")


# ---------------------------------------------------------------- Рисунок 2
def fig_network():
    fig, ax = new_ax(10, 5.6, (0, 14), (0, 8))
    box(ax, 7, 7.3, 3.4, 1.0, "Интернет", fs=11, fc="#e8eef7", bold=True)
    box(ax, 7, 5.6, 4.4, 0.9, "Маршрутизатор (ограничение доступа)", fs=9)
    line(ax, [(7, 6.8), (7, 6.05)])
    box(ax, 7, 4.2, 5.4, 0.9, "Коммутатор 24 порта, локальная сеть 1 Гбит/с", fs=9)
    line(ax, [(7, 5.15), (7, 4.65)])
    devs = [
        (1.9, "Сервер базы данных\nWindows Server,\nMySQL 8.0", "#e2efe2"),
        (5.3, "Рабочая станция\nменеджера", "white"),
        (8.7, "Рабочая станция\nкладовщика", "white"),
        (12.1, "Рабочая станция\nруководителя", "white"),
    ]
    for x, n, fc in devs:
        box(ax, x, 1.9, 3.1, 1.7, n, fs=8.5, fc=fc)
        elbow(ax, (7, 3.75), (x, 2.75), mid=(x, 3.3))
    save(fig, "fig02_network.png")


# ---------------------------------------------------------------- Рисунок 3
def fig_infological():
    fig, ax = new_ax(11, 7, (-0.8, 15.3), (1.7, 9.3))
    ew, eh = 2.4, 0.9
    # сущности
    box(ax, 2.3, 8.3, ew, eh, "Категория", fs=10, bold=True)
    box(ax, 2.3, 5.6, ew, eh, "Товар", fs=10, bold=True)
    box(ax, 2.3, 2.6, ew, eh, "Склад", fs=10, bold=True)
    box(ax, 12.0, 8.3, ew, eh, "Поставщик", fs=10, bold=True)
    box(ax, 12.0, 5.6, ew, eh, "Накладная", fs=10, bold=True)
    box(ax, 12.0, 2.6, ew, eh, "Пользователь", fs=10, bold=True)
    # отношения-ромбы
    diamond(ax, 2.3, 6.95, 2.0, 1.0, "относится\nк", fs=7.5)
    diamond(ax, 2.3, 4.15, 2.0, 1.0, "хранится\nна", fs=7.5)
    diamond(ax, 7.15, 5.6, 3.0, 1.2, "входит в состав\n(позиция)", fs=7.5)
    diamond(ax, 12.0, 6.95, 2.2, 1.0, "поставляет", fs=7.5)
    diamond(ax, 12.0, 4.15, 2.2, 1.0, "оформляет", fs=7.5)
    # связи
    line(ax, [(2.3, 7.85), (2.3, 7.45)])
    line(ax, [(2.3, 6.45), (2.3, 6.05)])
    line(ax, [(2.3, 5.15), (2.3, 4.65)])
    line(ax, [(2.3, 3.65), (2.3, 3.05)])
    line(ax, [(3.5, 5.6), (5.65, 5.6)])
    line(ax, [(8.65, 5.6), (10.8, 5.6)])
    line(ax, [(12.0, 7.85), (12.0, 7.45)])
    line(ax, [(12.0, 6.45), (12.0, 6.05)])
    line(ax, [(12.0, 5.15), (12.0, 4.65)])
    line(ax, [(12.0, 3.65), (12.0, 3.05)])
    # кардинальность
    ax.text(3.0, 7.7, "1", fontsize=9)
    ax.text(3.0, 6.15, "N", fontsize=9)
    ax.text(3.0, 5.0, "M", fontsize=9)
    ax.text(3.0, 3.15, "N", fontsize=9)
    ax.text(4.1, 5.8, "1", fontsize=9)
    ax.text(9.9, 5.8, "N", fontsize=9)
    ax.text(11.2, 7.7, "1", fontsize=9)
    ax.text(11.2, 6.15, "N", fontsize=9)
    ax.text(11.2, 5.0, "1", fontsize=9)
    ax.text(11.2, 3.15, "N", fontsize=9)
    # атрибуты-овалы (вне рамок сущностей)
    oval(ax, 0.2, 6.3, 1.7, 0.7, "наименование", fs=7)
    line(ax, [(1.05, 6.3), (1.1, 5.95)])
    oval(ax, 0.3, 4.9, 1.5, 0.7, "цена", fs=7)
    line(ax, [(1.05, 4.9), (1.1, 5.25)])
    oval(ax, 13.95, 6.3, 1.4, 0.7, "номер", fs=7)
    line(ax, [(13.25, 6.3), (13.2, 5.95)])
    oval(ax, 13.95, 4.9, 1.4, 0.7, "дата", fs=7)
    line(ax, [(13.25, 4.9), (13.2, 5.25)])
    save(fig, "fig03_infological.png")


# ---------------------------------------------------------------- Рисунок 4
def fig_schema():
    """Схема данных: прямоугольники со списком атрибутов, связи 1:N."""
    import matplotlib.patches as mpatches
    fig, ax = new_ax(12, 8, (0, 16), (1.2, 10.9))
    w = 3.0
    rows_top = {1: 10.4, 2: 6.1}   # верхние кромки рядов

    def ent(x, row, name, attrs):
        n = len(attrs)
        h = 0.55 + 0.30 * n + 0.12
        y_top = rows_top[row]
        y_bot = y_top - h
        ax.add_patch(FancyBboxPatch((x - w / 2, y_bot), w, h,
                                    boxstyle="round,pad=0.01,rounding_size=0.05",
                                    fc="white", ec=EC, lw=1.3, zorder=3))
        ax.add_patch(mpatches.Rectangle((x - w / 2 + 0.035, y_top - 0.55),
                                        w - 0.07, 0.51, fc="#dce6f1", ec=EC,
                                        lw=0.9, zorder=4))
        ax.text(x, y_top - 0.29, name, ha="center", va="center", fontsize=9,
                fontweight="bold", zorder=5)
        ax.text(x - w / 2 + 0.18, y_top - 0.68, "\n".join(attrs), ha="left",
                va="top", fontsize=7.4, linespacing=1.45, zorder=5)
        return y_top, y_bot

    # первый ряд
    ent(2.2, 1, "Категория", ["id — PK", "name", "description"])
    ent(6.2, 1, "Пользователь", ["id — PK", "login", "password", "role"])
    ent(10.2, 1, "Поставщик", ["id — PK", "name", "inn", "phone"])
    ent(14.0, 1, "Склад", ["id — PK", "name", "address"])
    # второй ряд
    ent(2.2, 2, "Товар", ["id — PK", "article", "name",
                          "category_id — FK", "price"])
    ent(6.2, 2, "Остаток", ["id — PK", "product_id — FK",
                            "warehouse_id — FK", "quantity"])
    ent(10.2, 2, "Накладная", ["id — PK", "number", "invoice_date",
                               "supplier_id — FK", "warehouse_id — FK",
                               "user_id — FK"])
    ent(14.0, 2, "Позиция накладной", ["id — PK", "invoice_id — FK",
                                        "product_id — FK", "quantity", "price"])

    def link(pts, l1="1", l2="N"):
        import math
        line(ax, pts, lw=1.2)

        def place(p_edge, p_back, txt, outward, side):
            dx, dy = p_edge[0] - p_back[0], p_edge[1] - p_back[1]
            d = math.hypot(dx, dy) or 1
            ux, uy = dx / d, dy / d
            px, py = -uy, ux
            sign = 1 if outward else -1
            lx = p_edge[0] + sign * ux * 0.4 + px * 0.17 * side
            ly = p_edge[1] + sign * uy * 0.4 + py * 0.17 * side
            ax.text(lx, ly, txt, fontsize=9, zorder=6, ha="center", va="center",
                    bbox=dict(fc="white", ec="none", pad=0.4))

        place(pts[0], pts[1], l1, outward=True, side=1)
        place(pts[-1], pts[-2], l2, outward=False, side=-1)

    # Категория -> Товар
    link([(2.2, 8.75), (2.2, 6.1)])
    # Пользователь -> Накладная
    link([(6.2, 8.45), (6.2, 7.3), (9.6, 7.3), (9.6, 6.1)])
    # Поставщик -> Накладная
    link([(10.2, 8.45), (10.2, 6.1)])
    # Склад -> Накладная
    link([(14.3, 8.75), (14.3, 7.1), (11.4, 7.1), (11.4, 6.1)])
    # Склад -> Остаток
    link([(13.7, 8.75), (13.7, 7.7), (5.5, 7.7), (5.5, 6.1)])
    # Товар -> Остаток
    link([(3.7, 5.0), (4.7, 5.0)])
    # Накладная -> Позиция накладной
    link([(11.7, 5.0), (12.5, 5.0)])
    # Товар -> Позиция накладной
    link([(2.2, 3.9), (2.2, 2.5), (14.0, 2.5), (14.0, 3.9)])
    save(fig, "fig04_schema.png")


# ---------------------------------------------------------------- Рисунок 5
def fig_er():
    """ER-диаграмма (нотация «воронья лапка») с корректными связями."""
    import math
    fig, ax = new_ax(12, 8, (0, 16), (2.4, 10.6))
    w, h = 3.0, 1.1
    r1, r2 = 9.5, 5.2          # центры рядов
    pos = {
        "Категория": (2.2, r1), "Пользователь": (6.2, r1),
        "Поставщик": (10.2, r1), "Склад": (14.0, r1),
        "Товар": (2.2, r2), "Остаток": (6.2, r2),
        "Накладная": (10.2, r2), "Позиция накладной": (14.0, r2),
    }
    for name, (x, y) in pos.items():
        box(ax, x, y, w, h, name, fs=9.5, bold=True, fc="#dce6f1")

    def link(pts, verb, lab_off=(0, 0)):
        # «1» у родителя (засечка), «N» у потомка (воронья лапка)
        crow(ax, pts[0], pts[1], one=True)
        crow(ax, pts[-1], pts[-2], one=False)
        line(ax, pts, lw=1.1, z=1)

        def card(p_edge, p_back, txt, outward, side):
            dx, dy = p_edge[0] - p_back[0], p_edge[1] - p_back[1]
            d = math.hypot(dx, dy) or 1
            ux, uy = dx / d, dy / d
            s = 0.5 if outward else -0.5
            ax.text(p_edge[0] + ux * s + (-uy) * 0.2 * side,
                    p_edge[1] + uy * s + (ux) * 0.2 * side, txt, fontsize=8,
                    zorder=6, ha="center", va="center",
                    bbox=dict(fc="white", ec="none", pad=0.4))

        card(pts[0], pts[1], "1", outward=True, side=1)
        card(pts[-1], pts[-2], "N", outward=False, side=-1)
        # глагол-подпись у середины связи
        if len(pts) == 2:
            m = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
        else:
            m = ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2)
        ax.text(m[0] + lab_off[0], m[1] + lab_off[1], verb, fontsize=8.5,
                style="italic", zorder=6, ha="center", va="center",
                bbox=dict(fc="white", ec="none", pad=0.5))

    # Категория -> Товар
    link([(2.2, r1 - h / 2), (2.2, r2 + h / 2)], "относится к", lab_off=(0.34, 0))
    # Товар -> Остаток
    link([(2.2 + w / 2, r2), (6.2 - w / 2, r2)], "имеет", lab_off=(0, 0.62))
    # Пользователь -> Накладная
    link([(6.2, r1 - h / 2), (6.2, 7.2), (9.6, 7.2), (9.6, r2 + h / 2)],
         "оформляет", lab_off=(0, -0.3))
    # Поставщик -> Накладная
    link([(10.2, r1 - h / 2), (10.2, r2 + h / 2)], "поставляет", lab_off=(0.34, 0))
    # Склад -> Накладная
    link([(14.3, r1 - h / 2), (14.3, 6.7), (11.4, 6.7), (11.4, r2 + h / 2)],
         "принимает", lab_off=(0, 0.3))
    # Склад -> Остаток
    link([(13.7, r1 - h / 2), (13.7, 7.5), (5.5, 7.5), (5.5, r2 + h / 2)],
         "хранится", lab_off=(0, 0.3))
    # Накладная -> Позиция накладной
    link([(10.2 + w / 2, r2), (14.0 - w / 2, r2)], "содержит", lab_off=(0, 0.62))
    # Товар -> Позиция накладной
    link([(2.2, r2 - h / 2), (2.2, 3.3), (14.0, 3.3), (14.0, r2 - h / 2)],
         "входит в состав", lab_off=(0, 0.3))
    save(fig, "fig05_er.png")


# ---------------------------------------------------------------- Рисунок 6
def fig_physical():
    tables = [
        ("users", ["id  INT  PK", "login  VARCHAR(50)  UQ", "password  VARCHAR(255)",
                   "full_name  VARCHAR(100)", "role  ENUM"]),
        ("categories", ["id  INT  PK", "name  VARCHAR(100)  UQ", "description  VARCHAR(255)"]),
        ("suppliers", ["id  INT  PK", "name  VARCHAR(100)", "inn  VARCHAR(12)  UQ",
                       "phone  VARCHAR(20)", "address  VARCHAR(255)"]),
        ("warehouses", ["id  INT  PK", "name  VARCHAR(100)  UQ", "address  VARCHAR(255)"]),
        ("products", ["id  INT  PK", "article  VARCHAR(30)  UQ", "name  VARCHAR(150)",
                      "category_id  INT  FK", "price  DECIMAL(12,2)"]),
        ("stocks", ["id  INT  PK", "product_id  INT  FK", "warehouse_id  INT  FK",
                    "quantity  DECIMAL(12,2)", "UQ (product_id, warehouse_id)"]),
        ("invoices", ["id  INT  PK", "number  VARCHAR(20)  UQ", "invoice_date  DATE",
                      "supplier_id  INT  FK", "warehouse_id  INT  FK", "user_id  INT  FK"]),
        ("invoice_items", ["id  INT  PK", "invoice_id  INT  FK", "product_id  INT  FK",
                           "quantity  DECIMAL(12,2)", "price  DECIMAL(12,2)"]),
    ]
    fig, ax = new_ax(13, 7.5, (0, 26), (1.9, 14.4))
    w = 6.0
    xs = [3.4, 9.9, 16.4, 22.9]
    tops = [13.5, 8.7]          # верхние кромки рядов (выравнивание по верху)
    for i, (name, cols) in enumerate(tables):
        x = xs[i % 4]
        n = len(cols)
        h = 0.75 + 0.52 * n
        y = tops[i // 4] - h / 2
        # заголовок
        box(ax, x, y + h / 2 - 0.37, w, 0.74, name, fs=10, bold=True,
            fc="#dce6f1", rounding=0.04)
        # тело
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                    boxstyle="square,pad=0.01", fc="white",
                                    ec=EC, lw=1.2, zorder=3))
        # перекрыть верх тела заголовком
        box(ax, x, y + h / 2 - 0.37, w, 0.74, name, fs=10, bold=True,
            fc="#dce6f1", rounding=0.04)
        ax.text(x - w / 2 + 0.25, y + h / 2 - 0.9, "\n".join(cols),
                ha="left", va="top", fontsize=7.6, linespacing=1.5,
                family="DejaVu Sans Mono", zorder=4)
    ax.text(13, 2.7, "PK — первичный ключ, FK — внешний ключ, UQ — уникальное ограничение",
            ha="center", fontsize=8.5, style="italic")
    save(fig, "fig06_physical.png")


if __name__ == "__main__":
    fig_org()
    fig_network()
    fig_infological()
    fig_schema()
    fig_er()
    fig_physical()
