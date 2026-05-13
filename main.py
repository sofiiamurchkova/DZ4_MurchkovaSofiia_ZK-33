import pandas as pd
from sqlalchemy import create_engine
import time
from sqlalchemy.exc import OperationalError

# Параметри підключення
DB_URL = "mysql+mysqlconnector://user:password@localhost:3306/my_database"
MAX_RETRIES = 10
RETRY_DELAY = 10


def get_data():
    engine = create_engine(DB_URL)
    attempt = 1

    while attempt <= MAX_RETRIES:
        try:
            print(f"Спроба підключення {attempt}/{MAX_RETRIES}...")
            # Перевірка з'єднання та зчитування даних
            with engine.connect() as connection:
                df = pd.read_sql("SELECT * FROM titanic", connection)
                return df
        except OperationalError:
            print(f"База даних ще не готова. Очікування {RETRY_DELAY} секунд...")
            time.sleep(RETRY_DELAY)
            attempt += 1

    raise Exception("Не вдалося підключитися до бази даних після 10 спроб.")


if __name__ == "__main__":
    try:
        data = get_data()
        print("\nДані успішно завантажено:")
        print(data.head())
        print(f"\nЗагальна кількість рядків: {len(data)}")
        print("\nІнформація про типи та NULL-значення:")
        print(data.info())
    except Exception as e:
        print(f"Помилка: {e}")