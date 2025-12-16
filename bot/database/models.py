from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from bot.database.db import Base


# ---------------------------------------------------------
# Пользователь
# ---------------------------------------------------------

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    tg_id = Column(Integer, unique=True, index=True)

    sex = Column(String)
    age = Column(Integer)
    height = Column(Float)
    weight = Column(Float)

    goal = Column(String)
    activity = Column(String)
    workouts_per_week = Column(Integer)
    workout_type = Column(String)
    workout_duration = Column(Integer)

    budget = Column(String)
    cooking_time = Column(Integer)

    # связи
    anthropometry = relationship("Anthropometry", back_populates="user", uselist=False)
    restrictions = relationship("Restrictions", back_populates="user", uselist=False)


# ---------------------------------------------------------
# АНТРОПОМЕТРИЯ
# ---------------------------------------------------------

class Anthropometry(Base):
    __tablename__ = "anthropometry"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="anthropometry")

    waist = Column(Float)     # талия
    neck = Column(Float)      # шея
    hips = Column(Float)      # бёдра
    body_fat = Column(Float)  # % жира
    somatotype = Column(String)  # ectomorph / mesomorph / endomorph


# ---------------------------------------------------------
# ОГРАНИЧЕНИЯ ПИТАНИЯ
# ---------------------------------------------------------

class Restrictions(Base):
    __tablename__ = "restrictions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="restrictions")

    allergens = Column(String)  # JSON list (stored as string)
    disliked = Column(String)   # JSON list
    diet_type = Column(String)


# ---------------------------------------------------------
# ПРОДУКТ
# ---------------------------------------------------------

class Food(Base):
    __tablename__ = "foods"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)
    kcal = Column(Float, nullable=False)
    protein = Column(Float, nullable=False)
    fat = Column(Float, nullable=False)
    carbs = Column(Float, nullable=False)

    # NEW
    category = Column(String, nullable=False)      # breakfast / protein / vegetables / fruits / snacks / side
    allergens = Column(String, default="[]")       # JSON list
    cooking_time = Column(Integer, default=10)     # minutes
    cost_level = Column(String, default="medium")  # low / medium / high

