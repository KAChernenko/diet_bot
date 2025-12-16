from bot.database.db import Base, engine
from bot.database import models

print("Создание таблиц...")
Base.metadata.create_all(bind=engine)
print("Готово!")
