import sqlite3

def create_connection(db_file):
    """ Створює з'єднання з базою даних SQLite """
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"Connected to {db_file}")
    except sqlite3.Error as e:
        print(e)
    return conn

def main():
    database = "hw1_database.db"

    conn = create_connection(database)

    with conn:
        cursor = conn.cursor()

        # --- 1) Створити базу даних (таблицю) з Д/З-1 ---
        
        cursor.execute("DROP TABLE IF EXISTS staff")
        
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS staff (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            position TEXT NOT NULL,
            birth_year INTEGER NOT NULL,
            salary INTEGER NOT NULL,
            is_remote BOOLEAN NOT NULL
        );
        """
        cursor.execute(create_table_sql)
        print("1. Таблиця 'staff' успішно створена.")

        # --- 2) Наповнити базу даними (INSERT ... VALUES ...) ---
        
        staff_data = [
            ('Петро', 'Junior', 2005, 500, 0),   # Row 1
            ('Марія', 'Middle', 2003, 800, 1),   # Row 2
            ('Олесь', 'Senior', 1995, 2500, 1),  # Row 3
            ('Дмитро', 'Lead', 1994, 4530, 0)    # Row 4
        ]

        cursor.executemany("INSERT INTO staff (name, position, birth_year, salary, is_remote) VALUES (?, ?, ?, ?, ?)", staff_data)
        print(f"2. Додано {len(staff_data)} записів у таблицю.")

        # --- 3) Виконати SELECT запити ---
        print("\n--- 3.1 Всі співробітники (Перевірка INSERT) ---")
        cursor.execute("SELECT * FROM staff")
        rows = cursor.fetchall()
        for row in rows:
            print(row)

        print("\n--- 3.2 Вибірка: Ім'я та Посада тих, хто працює віддалено (аналог WHERE з ДЗ-2) ---")
        cursor.execute("SELECT name, position FROM staff WHERE is_remote = 1")
        rows = cursor.fetchall()
        for row in rows:
            print(f"Remote worker: {row[0]} ({row[1]})")

        print("\n--- 3.3 Вибірка: Співробітники із зарплатою більше 1000 ---")
        cursor.execute("SELECT name, salary FROM staff WHERE salary > 1000")
        rows = cursor.fetchall()
        for row in rows:
            print(f"High earner: {row[0]} - ${row[1]}")

        # --- 4) Оновити записи (UPDATE ... SET ... WHERE ...) ---
        print("\n--- 4. Оновлення даних (Петро отримав підвищення до Middle і зарплату 900) ---")
        update_sql = """
        UPDATE staff 
        SET salary = 900, position = 'Middle' 
        WHERE name = 'Петро'
        """
        cursor.execute(update_sql)
        conn.commit()
        print("Дані оновлено.")

        # --- 5) Перевірка результатів SELECT після оновлення ---
        print("\n--- 5. Перевірка змін (SELECT по Петру) ---")
        cursor.execute("SELECT name, position, salary FROM staff WHERE name = 'Петро'")
        updated_petro = cursor.fetchone()
        print(f"Оновлений запис: {updated_petro}")
        
        cursor.execute("SELECT * FROM staff")
        final_rows = cursor.fetchall()

if __name__ == '__main__':
    main()