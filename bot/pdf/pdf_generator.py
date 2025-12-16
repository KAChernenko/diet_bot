from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


def generate_weekly_pdf(user, weekly_menu, macros, file_path):
    styles = getSampleStyleSheet()
    story = []

    title = Paragraph(
        f"<b>План питания на неделю для пользователя #{user.id}</b>",
        styles["Title"]
    )
    story.append(title)
    story.append(Spacer(1, 20))

    user_info = (
        f"<b>Пол:</b> {user.sex}<br/>"
        f"<b>Возраст:</b> {user.age}<br/>"
        f"<b>Рост:</b> {user.height} см<br/>"
        f"<b>Вес:</b> {user.weight} кг<br/>"
        f"<b>Цель:</b> {user.goal}<br/>"
        f"<b>Активность:</b> {user.activity}<br/>"
        f"<b>Тип тренировок:</b> {user.workout_type}<br/>"
        f"<b>Длительность тренировки:</b> {user.workout_duration} мин<br/>"
        f"<b>Соматотип:</b> {user.anthropometry.somatotype}<br/>"
        f"<b>Процент жира:</b> {user.anthropometry.body_fat}%<br/>"
    )

    story.append(Paragraph("<b>Параметры пользователя:</b>", styles["Heading2"]))
    story.append(Paragraph(user_info, styles["BodyText"]))
    story.append(Spacer(1, 20))

    macros_info = (
        f"<b>Белки:</b> {macros['protein_g']} г/день<br/>"
        f"<b>Жиры:</b> {macros['fat_g']} г/день<br/>"
        f"<b>Углеводы:</b> {macros['carbs_g']} г/день<br/>"
    )

    story.append(Paragraph("<b>Рекомендуемые макронутриенты:</b>", styles["Heading2"]))
    story.append(Paragraph(macros_info, styles["BodyText"]))
    story.append(Spacer(1, 20))

    story.append(Paragraph("<b>План питания по дням:</b>", styles["Heading2"]))

    for day, menu in weekly_menu.items():
        story.append(Paragraph(f"<b>День {day}</b>", styles["Heading3"]))

        items = menu["items"]
        data = [["Продукт", "Ккал"]]

        for f in items:
            data.append([f["name"], f["kcal"]])

        data.append(["<b>Итого:</b>", f"<b>{menu['total_kcal']}</b>"])

        table = Table(data, colWidths=[300, 100])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
            ("ALIGN", (1, 1), (-1, -1), "CENTER"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("BACKGROUND", (0, -1), (-1, -1), colors.lightgrey),
        ]))

        story.append(table)
        story.append(Spacer(1, 20))

    doc = SimpleDocTemplate(file_path, pagesize=A4)
    doc.build(story)

    print(f"PDF создан: {file_path}")
