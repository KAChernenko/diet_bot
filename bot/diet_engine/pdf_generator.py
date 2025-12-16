from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

import os


# ---------------------------------------------------------
# РЕГИСТРАЦИЯ ШРИФТА С ПОДДЕРЖКОЙ КИРИЛЛИЦЫ
# ---------------------------------------------------------

FONT_PATH = "bot/fonts/DejaVuSans.ttf"

if os.path.exists(FONT_PATH):
    pdfmetrics.registerFont(TTFont("DejaVu", FONT_PATH))
else:
    raise FileNotFoundError("Файл шрифта не найден! Помести DejaVuSans.ttf в bot/fonts/")


# ---------------------------------------------------------
# СТИЛИ
# ---------------------------------------------------------

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Russian",
                          fontName="DejaVu",
                          fontSize=12,
                          leading=16))

styles.add(ParagraphStyle(name="Header",
                          fontName="DejaVu",
                          fontSize=18,
                          leading=22,
                          spaceAfter=12))

styles.add(ParagraphStyle(name="MealHeader",
                          fontName="DejaVu",
                          fontSize=14,
                          leading=18,
                          spaceBefore=10,
                          spaceAfter=4))


# ---------------------------------------------------------
# ПРИМЕНЕНИЕ ШРИФТА К ТАБЛИЦЕ
# ---------------------------------------------------------

def apply_font(table):
    table.setStyle([
        ("FONTNAME", (0, 0), (-1, -1), "DejaVu"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
    ])
    return table


# ---------------------------------------------------------
# ГЕНЕРАЦИЯ PDF НА ОДИН ДЕНЬ
# ---------------------------------------------------------

def generate_day_pdf(menu: dict, user, pdf_path: str):
    """
    menu = {
        'breakfast': [{name, portion, kcal}],
        'lunch': [...],
        'dinner': [...],
        'snack': [...],
        'total_kcal': 1700,
        'target_kcal': 1800
    }
    """

    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    story = []

    # -----------------------------------------------------
    # Заголовок
    # -----------------------------------------------------
    story.append(Paragraph("Персональный план питания", styles["Header"]))

    # -----------------------------------------------------
    # Информация о пользователе
    # -----------------------------------------------------
    user_info = f"""
    <b>Цель:</b> {user.goal}<br/>
    <b>Пол:</b> {user.sex}<br/>
    <b>Возраст:</b> {user.age}<br/>
    <b>Рост:</b> {user.height} см<br/>
    <b>Вес:</b> {user.weight} кг<br/>
    <b>Дневная норма калорий:</b> {menu['target_kcal']} ккал<br/>
    """

    story.append(Paragraph(user_info, styles["Russian"]))
    story.append(Spacer(1, 18))

    # -----------------------------------------------------
    # ФУНКЦИЯ ДОБАВЛЕНИЯ БЛОКА ПИТАНИЯ
    # -----------------------------------------------------
    def add_meal_block(title, items):
        story.append(Paragraph(f"<b>{title}</b>", styles["MealHeader"]))

        table_data = [["Блюдо", "Порция (г)", "Ккал"]]

        for item in items:
            table_data.append([
                item["name"],
                item["portion"],
                item["kcal"]
            ])

        table = Table(table_data, colWidths=[200, 80, 60])
        table = apply_font(table)

        table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("ALIGN", (1, 1), (-1, -1), "CENTER")
        ]))

        story.append(table)
        story.append(Spacer(1, 14))

    # -----------------------------------------------------
    # Добавляем все приёмы пищи
    # -----------------------------------------------------
    add_meal_block("Завтрак", menu["breakfast"])
    add_meal_block("Обед", menu["lunch"])
    add_meal_block("Ужин", menu["dinner"])
    add_meal_block("Перекус", menu["snack"])

    # -----------------------------------------------------
    # Итог калорийности
    # -----------------------------------------------------
    summary_text = f"""
    <b>ИТОГО за день:</b> {menu['total_kcal']} ккал<br/>
    <b>Целевая калорийность:</b> {menu['target_kcal']} ккал
    """
    story.append(Paragraph(summary_text, styles["Russian"]))

    # -----------------------------------------------------
    # Сохраняем PDF
    # -----------------------------------------------------
    doc.build(story)
    return pdf_path
