from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

import os


# ---------------------------------------------------------
# РЕГИСТРАЦИЯ ШРИФТА ДЛЯ КИРИЛЛИЦЫ
# ---------------------------------------------------------

FONT_PATH = "bot/fonts/DejaVuSans.ttf"

if os.path.exists(FONT_PATH):
    pdfmetrics.registerFont(TTFont("DejaVu", FONT_PATH))
else:
    raise FileNotFoundError("Помести DejaVuSans.ttf в bot/fonts/")


# ---------------------------------------------------------
# СТИЛИ PDF
# ---------------------------------------------------------

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Header",
                          fontName="DejaVu",
                          fontSize=20,
                          leading=24,
                          spaceAfter=12))

styles.add(ParagraphStyle(name="SubHeader",
                          fontName="DejaVu",
                          fontSize=14,
                          leading=18,
                          spaceAfter=10))

styles.add(ParagraphStyle(name="Text",
                          fontName="DejaVu",
                          fontSize=12,
                          leading=16))


styles.add(ParagraphStyle(name="MealHeader",
                          fontName="DejaVu",
                          fontSize=14,
                          leading=18,
                          spaceBefore=10,
                          spaceAfter=4))


def apply_font(table):
    table.setStyle([
        ("FONTNAME", (0, 0), (-1, -1), "DejaVu"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
    ])
    return table


# ---------------------------------------------------------
# ГЕНЕРАЦИЯ ТАБЛИЦЫ ПРИЁМА ПИЩИ
# ---------------------------------------------------------

def meal_table(meal_items):
    data = [["Блюдо", "Порция (г)", "Ккал"]]

    for item in meal_items:
        data.append([
            item["name"],
            item["portion"],
            item["kcal"]
        ])

    table = Table(data, colWidths=[220, 80, 60])
    table = apply_font(table)

    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("ALIGN", (1, 1), (-1, -1), "CENTER")
    ]))

    return table


# ---------------------------------------------------------
# ГЕНЕРАЦИЯ PDF НА НЕДЕЛЮ
# ---------------------------------------------------------

def generate_week_pdf(week_menu: dict, user, macros: dict, pdf_path: str):
    """
    week_menu = {
        1: { "breakfast": [...], "lunch": [...], "dinner": [...], "snack": [...], "total_kcal": ..., "target_kcal": ... },
        2: {...},
        ...
        7: {...}
    }
    """

    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    story = []

    # -----------------------------------------------------
    # ОБЛОЖКА / ТИТУЛ
    # -----------------------------------------------------

    story.append(Paragraph("Персональный план питания на неделю", styles["Header"]))
    story.append(Spacer(1, 20))

    user_text = f"""
    <b>Цель:</b> {user.goal}<br/>
    <b>Пол:</b> {user.sex}<br/>
    <b>Возраст:</b> {user.age}<br/>
    <b>Рост:</b> {user.height} см<br/>
    <b>Вес:</b> {user.weight} кг<br/>
    <b>Средняя дневная норма калорий:</b> {week_menu[1]['target_kcal']} ккал<br/>
    """
    story.append(Paragraph(user_text, styles["Text"]))
    story.append(Spacer(1, 20))

    # БЖУ
    story.append(Paragraph("<b>Рекомендуемые БЖУ:</b>", styles["SubHeader"]))

    macro_table = Table([
        ["Белки (г)", "Жиры (г)", "Углеводы (г)"],
        [macros["protein"], macros["fat"], macros["carbs"]]
    ], colWidths=[100, 100, 120])

    macro_table = apply_font(macro_table)
    macro_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("ALIGN", (0, 0), (-1, -1), "CENTER")
    ]))

    story.append(macro_table)
    story.append(PageBreak())


    # -----------------------------------------------------
    # 7 ДНЕЙ МЕНЮ
    # -----------------------------------------------------

    days_names = ["Понедельник", "Вторник", "Среда",
                  "Четверг", "Пятница", "Суббота", "Воскресенье"]

    for day_number, day_menu in week_menu.items():

        story.append(Paragraph(f"{days_names[day_number-1]}", styles["SubHeader"]))

        # Завтрак
        story.append(Paragraph("<b>Завтрак</b>", styles["MealHeader"]))
        story.append(meal_table(day_menu["breakfast"]))
        story.append(Spacer(1, 10))

        # Обед
        story.append(Paragraph("<b>Обед</b>", styles["MealHeader"]))
        story.append(meal_table(day_menu["lunch"]))
        story.append(Spacer(1, 10))

        # Ужин
        story.append(Paragraph("<b>Ужин</b>", styles["MealHeader"]))
        story.append(meal_table(day_menu["dinner"]))
        story.append(Spacer(1, 10))

        # Перекус
        story.append(Paragraph("<b>Перекус</b>", styles["MealHeader"]))
        story.append(meal_table(day_menu["snack"]))
        story.append(Spacer(1, 10))

        # Итоги дня
        summary_text = f"""
        <b>Итого за день:</b> {day_menu['total_kcal']} ккал <br/>
        <b>Цель:</b> {day_menu['target_kcal']} ккал
        """
        story.append(Paragraph(summary_text, styles["Text"]))

        # Разрыв страницы
        if day_number != 7:
            story.append(PageBreak())

    # -----------------------------------------------------
    # Генерация PDF
    # -----------------------------------------------------

    doc.build(story)
    return pdf_path
