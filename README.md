# PostgreSQL Project (JOIN + SUM)

Учебный проект по работе с PostgreSQL из Python.  
Цель — смоделировать связи между таблицами и выполнить агрегирующий запрос с `JOIN + SUM`.

---

## 📌 Цель задания

- Создать связанные таблицы `users` и `orders`
- Добавить данные через Python с использованием `psycopg2`
- Выполнить агрегирующий запрос:
  - сумма заказов по каждому пользователю
  - показать всех пользователей, включая тех, у кого нет заказов
- Проверить работу `ON DELETE CASCADE`
- Корректно обработать ошибки и закрывать соединение

---

## 🧱 Структура проекта
PostgreSQLproject/
├── main.py
├── postgres_driver.py
├── requirements.txt
├── .env.example
├── README.md


---

## 🗄️ Структура базы данных

### Таблица `users`

```sql
CREATE TABLE users (
  id   SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  age  INT CHECK (age >= 0)
);

Таблица orders
CREATE TABLE orders (
  id         SERIAL PRIMARY KEY,
  user_id    INT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  amount     NUMERIC(10,2) NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);


Установка и запуск
1️⃣ Установить зависимости
pip install -r requirements.txt

2️⃣ Настроить переменные окружения
Создайте файл .env на основе .env.example:

DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your_password

3️⃣ Запустить проект
python main.py

При запуске:
создаются таблицы (если их нет)
добавляются пользователи и заказы
выводится агрегированный результат в консоль

Пример вывода:
Агрегированные данные по пользователям:
Иван — 1250.00
Мария — 850.50
Петр — 0.00

📊 Агрегирующий запрос
SELECT u.name,
       COALESCE(SUM(o.amount), 0) AS total_amount
FROM users u
LEFT JOIN orders o ON o.user_id = u.id
GROUP BY u.id, u.name
ORDER BY total_amount DESC;

🧪 Проверка ON DELETE CASCADE

Для проверки каскадного удаления:
удаляется пользователь с заказами
связанные заказы удаляются автоматически
Это можно проверить через Python-код или через pgAdmin.

🛡️ Обработка ошибок
Используется try / except psycopg2.Error
Соединение с БД гарантированно закрывается в finally

🧰 Используемые технологии

Python 3
PostgreSQL
psycopg2
python-dotenv
pgAdmin / SQLTools (для просмотра данных)
