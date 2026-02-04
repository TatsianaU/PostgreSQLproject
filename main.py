import sys
import io

# Установка кодировки UTF-8 для консоли Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from postgres_driver import PostgresDriver


def main():
    """Основная функция для демонстрации работы с PostgresDriver."""
    driver = None
    
    try:
        # Создание экземпляра драйвера
        driver = PostgresDriver()
        
        # Создание таблиц
        driver.create_tables()
        
        # Добавление пользователей
        user1_id = driver.add_user("Иван", 25)
        user2_id = driver.add_user("Мария", 30)
        user3_id = driver.add_user("Петр", 28)
        
        # Добавление заказов разным пользователям
        driver.add_order(user1_id, 1250.00)
        driver.add_order(user2_id, 850.50)
        
        # Получение агрегированных данных
        totals = driver.get_user_totals()
        
        # Вывод результатов в консоль
        print("\nАгрегированные данные по пользователям:")
        print("-" * 40)
        for name, total_amount in totals:
            print(f"{name} — {total_amount:.2f}")
        
    except Exception as e:
        print(f"Произошла ошибка: {e}")
    finally:
        # Гарантированное закрытие соединения
        if driver:
            driver.close()


if __name__ == "__main__":
    main()

