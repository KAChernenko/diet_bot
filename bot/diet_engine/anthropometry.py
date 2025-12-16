import math


# ---------------------------------------------------------
# Расчёт процента жира по формуле US Navy
# ---------------------------------------------------------

def calculate_body_fat(sex: str, waist: float, neck: float, height: float, hips: float = 0) -> float:
    """
    sex — male / female
    waist — талия (см)
    neck — шея (см)
    height — рост (см)
    hips — бёдра (см) (только для женщин)
    """
    try:
        if sex == "male":
            # Формула для мужчин
            body_fat = 495 / (
                1.0324 - 0.19077 * math.log10(waist - neck)
                + 0.15456 * math.log10(height)
            ) - 450
        else:
            # Формула для женщин
            body_fat = 495 / (
                1.29579 - 0.35004 * math.log10(waist + hips - neck)
                + 0.22100 * math.log10(height)
            ) - 450
    except Exception:
        # Если вдруг некорректные данные — возвращаем безопасное значение
        body_fat = 20

    return round(body_fat, 2)


# ---------------------------------------------------------
# Соматотип от процента жира
# ---------------------------------------------------------

def determine_somatotype(body_fat: float) -> str:
    """
    Жёсткие пороги — приближённая модель.
    """

    if body_fat < 14:
        return "ectomorph"   # худощавый
    elif body_fat < 22:
        return "mesomorph"   # спортивный
    else:
        return "endomorph"   # склонность к накоплению веса
