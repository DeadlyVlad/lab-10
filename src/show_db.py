from db import get_connection
from queries import format_table

TABLES = ["clients", "cars", "repairs"]


def print_table_structure(table_name: str) -> None:
    query = """
        SELECT
            column_name AS "Поле",
            data_type AS "Тип даних",
            character_maximum_length AS "Розмір",
            is_nullable AS "NULL",
            column_default AS "Значення за замовченням"
        FROM information_schema.columns
        WHERE table_schema = 'public' AND table_name = %s
        ORDER BY ordinal_position;
    """

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(query, (table_name,))
            rows = cur.fetchall()
            headers = [desc[0] for desc in cur.description]
            print("\n" + "=" * 110)
            print(f"СТРУКТУРА ТАБЛИЦІ: {table_name}")
            print("=" * 110)
            print(format_table(headers, rows))
    finally:
        conn.close()


def print_table_data(table_name: str) -> None:
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(f"SELECT * FROM {table_name} ORDER BY 1;")
            rows = cur.fetchall()
            headers = [desc[0] for desc in cur.description]
            print("\n" + "=" * 110)
            print(f"ДАНІ ТАБЛИЦІ: {table_name}")
            print("=" * 110)
            print(format_table(headers, rows))
    finally:
        conn.close()


def print_all_tables() -> None:
    for table_name in TABLES:
        print_table_structure(table_name)
        print_table_data(table_name)


if __name__ == "__main__":
    print_all_tables()
