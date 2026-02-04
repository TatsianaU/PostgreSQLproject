import os
import psycopg2
from psycopg2 import Error
from dotenv import load_dotenv


class PostgresDriver:
    """Класс для работы с PostgreSQL базой данных."""

    def __init__(self):
        """Инициализация и подключение к базе данных."""
        load_dotenv()

        self.conn = None
        try:
            self.conn = psycopg2.connect(
                host=os.getenv("DB_HOST", "localhost"),
                port=os.getenv("DB_PORT", "5432"),
                database=os.getenv("DB_NAME", "postgres"),
                user=os.getenv("DB_USER", "postgres"),
                password=os.getenv("DB_PASSWORD", "")
            )
        except Error as e:
            print(f"Ошибка подключения к базе данных: {e}")
            raise

    def create_tables(self):
        """Создание таблиц users и orders."""
        try:
            with self.conn:  # транзакция
                with self.conn.cursor() as cursor:
                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS users (
                            id   SERIAL PRIMARY KEY,
                            name TEXT NOT NULL,
                            age  INT CHECK (age >= 0)
                        );
                    """)

                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS orders (
                            id         SERIAL PRIMARY KEY,
                            user_id    INT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                            amount     NUMERIC(10,2) NOT NULL,
                            created_at TIMESTAMP DEFAULT NOW()
                        );
                    """)
        except Error as e:
            print(f"Ошибка при создании таблиц: {e}")
            raise

    def add_user(self, name: str, age: int) -> int:
        """Добавление пользователя и возврат его ID."""
        try:
            with self.conn:
                with self.conn.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO users (name, age) VALUES (%s, %s) RETURNING id;",
                        (name, age)
                    )
                    return cursor.fetchone()[0]
        except Error as e:
            print(f"Ошибка при добавлении пользователя: {e}")
            raise

    def add_order(self, user_id: int, amount: float) -> int:
        """Добавление заказа и возврат его ID."""
        try:
            with self.conn:
                with self.conn.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO orders (user_id, amount) VALUES (%s, %s) RETURNING id;",
                        (user_id, amount)
                    )
                    return cursor.fetchone()[0]
        except Error as e:
            print(f"Ошибка при добавлении заказа: {e}")
            raise

    def get_user_totals(self):
        """Получение суммы заказов по каждому пользователю."""
        try:
            with self.conn:
                with self.conn.cursor() as cursor:
                    cursor.execute("""
                        SELECT
                            u.name,
                            COALESCE(SUM(o.amount), 0) AS total_amount
                        FROM users u
                        LEFT JOIN orders o ON o.user_id = u.id
                        GROUP BY u.id, u.name
                        ORDER BY total_amount DESC;
                    """)
                    return cursor.fetchall()
        except Error as e:
            print(f"Ошибка при получении агрегированных данных: {e}")
            raise

    def close(self):
        """Закрытие соединения с БД."""
        if self.conn:
            self.conn.close()
