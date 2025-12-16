def training_bonus(workout_type: str, duration_min: int) -> float:
    """
    Примерная калорийность тренировки.
    """

    if duration_min <= 0:
        return 0

    if workout_type == "strength":
        return duration_min * 6.0
    elif workout_type == "cardio":
        return duration_min * 9.0
    else:
        return duration_min * 7.0
