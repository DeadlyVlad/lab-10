from psycopg2 import sql

from db import DB_CONFIG, MAINTENANCE_DB, get_connection


def create_database_if_not_exists() -> None:
    """Створює базу даних ford_workshop, якщо вона ще не створена."""
    conn = get_connection(MAINTENANCE_DB)
    conn.autocommit = True

    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s;",
                (DB_CONFIG["dbname"],),
            )
            exists = cur.fetchone()
            if not exists:
                cur.execute(
                    sql.SQL("CREATE DATABASE {} ENCODING 'UTF8';").format(
                        sql.Identifier(DB_CONFIG["dbname"])
                    )
                )
                print(f"Базу даних {DB_CONFIG['dbname']} створено.")
            else:
                print(f"База даних {DB_CONFIG['dbname']} вже існує.")
    finally:
        conn.close()


def recreate_tables() -> None:
    """Створює таблиці, ключі, зв'язки та обмеження цілісності."""
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    DROP TABLE IF EXISTS repairs CASCADE;
                    DROP TABLE IF EXISTS cars CASCADE;
                    DROP TABLE IF EXISTS clients CASCADE;

                    CREATE TABLE clients (
                        client_id SERIAL PRIMARY KEY,
                        company_name VARCHAR(100) NOT NULL UNIQUE,
                        bank_account VARCHAR(29) NOT NULL UNIQUE
                            CHECK (bank_account ~ '^UA[0-9]{27}$'),
                        phone VARCHAR(20) NOT NULL
                            CHECK (phone ~ '^\\+380\\([0-9]{2}\\)[0-9]{3}-[0-9]{2}-[0-9]{2}$'),
                        contact_person VARCHAR(100) NOT NULL,
                        address TEXT NOT NULL
                    );

                    CREATE TABLE cars (
                        car_id SERIAL PRIMARY KEY,
                        car_mark VARCHAR(20) NOT NULL
                            CHECK (car_mark IN ('fiesta', 'focus', 'fusion', 'mondeo')),
                        new_car_price NUMERIC(12, 2) NOT NULL
                            CHECK (new_car_price > 0),
                        client_id INTEGER NOT NULL REFERENCES clients(client_id)
                            ON UPDATE CASCADE
                            ON DELETE RESTRICT
                    );

                    CREATE TABLE repairs (
                        repair_id SERIAL PRIMARY KEY,
                        repair_start_date DATE NOT NULL,
                        car_id INTEGER NOT NULL REFERENCES cars(car_id)
                            ON UPDATE CASCADE
                            ON DELETE RESTRICT,
                        repair_type VARCHAR(20) NOT NULL
                            CHECK (repair_type IN ('гарантійний', 'плановий', 'капітальний')),
                        hourly_rate NUMERIC(10, 2) NOT NULL
                            CHECK (hourly_rate >= 0),
                        discount NUMERIC(5, 2) NOT NULL DEFAULT 0
                            CHECK (discount >= 0 AND discount <= 10),
                        repair_hours INTEGER NOT NULL
                            CHECK (repair_hours > 0)
                    );
                    """
                )
        print("Таблиці успішно створено.")
    finally:
        conn.close()


def seed_data() -> None:
    """Заповнює таблиці реалістичними тестовими даними."""
    clients = [
        ("ТОВ АвтоЛідер", "UA123456789012345678901234567", "+380(44)501-12-10", "Іваненко Петро", "м. Київ, вул. Перемоги, 12"),
        ("ПП ТрансСервіс", "UA223456789012345678901234567", "+380(67)215-43-11", "Коваленко Олена", "м. Бровари, вул. Незалежності, 8"),
        ("ТОВ Логістик Груп", "UA323456789012345678901234567", "+380(50)777-21-90", "Мельник Сергій", "м. Бориспіль, вул. Київський шлях, 45"),
        ("ФОП Гнатюк Андрій", "UA423456789012345678901234567", "+380(93)612-33-14", "Гнатюк Андрій", "м. Київ, вул. Січових Стрільців, 31"),
        ("ТОВ Комфорт Таксі", "UA523456789012345678901234567", "+380(63)441-59-18", "Романюк Марина", "м. Вишневе, вул. Європейська, 5"),
        ("ПП Експрес Драйв", "UA623456789012345678901234567", "+380(99)801-45-77", "Шевченко Богдан", "м. Ірпінь, вул. Університетська, 19"),
    ]

    cars = [
        ("fiesta", 530000.00, 1),
        ("focus", 790000.00, 1),
        ("fusion", 710000.00, 2),
        ("mondeo", 980000.00, 2),
        ("focus", 805000.00, 3),
        ("fiesta", 525000.00, 4),
        ("mondeo", 1010000.00, 5),
        ("fusion", 735000.00, 6),
    ]

    repairs = [
        ("2026-01-12", 1, "гарантійний", 450.00, 0.00, 4),
        ("2026-01-18", 2, "плановий", 520.00, 5.00, 6),
        ("2026-01-22", 3, "капітальний", 700.00, 8.00, 15),
        ("2026-02-03", 4, "гарантійний", 480.00, 0.00, 5),
        ("2026-02-11", 5, "плановий", 550.00, 4.00, 7),
        ("2026-02-20", 6, "гарантійний", 430.00, 0.00, 3),
        ("2026-03-01", 7, "капітальний", 750.00, 10.00, 18),
        ("2026-03-09", 8, "плановий", 500.00, 3.00, 8),
        ("2026-03-15", 1, "плановий", 470.00, 2.00, 5),
        ("2026-03-25", 2, "гарантійний", 510.00, 0.00, 4),
        ("2026-04-02", 3, "плановий", 520.00, 6.00, 9),
        ("2026-04-10", 4, "капітальний", 720.00, 7.00, 14),
        ("2026-04-16", 5, "гарантійний", 540.00, 0.00, 6),
        ("2026-04-23", 6, "капітальний", 680.00, 9.00, 12),
        ("2026-04-28", 7, "плановий", 560.00, 5.00, 10),
    ]

    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.executemany(
                    """
                    INSERT INTO clients
                        (company_name, bank_account, phone, contact_person, address)
                    VALUES (%s, %s, %s, %s, %s);
                    """,
                    clients,
                )

                cur.executemany(
                    """
                    INSERT INTO cars (car_mark, new_car_price, client_id)
                    VALUES (%s, %s, %s);
                    """,
                    cars,
                )

                cur.executemany(
                    """
                    INSERT INTO repairs
                        (repair_start_date, car_id, repair_type, hourly_rate, discount, repair_hours)
                    VALUES (%s, %s, %s, %s, %s, %s);
                    """,
                    repairs,
                )
        print("Таблиці заповнено даними: 6 клієнтів, 8 автомобілів, 15 ремонтів.")
    finally:
        conn.close()


def init_database() -> None:
    create_database_if_not_exists()
    recreate_tables()
    seed_data()


if __name__ == "__main__":
    init_database()
