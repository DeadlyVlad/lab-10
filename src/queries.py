from typing import Any, Iterable, Sequence

from db import get_connection

QUERY_DEFINITIONS = [
    (
        "1. Усі гарантійні ремонти, відсортовані за назвою клієнта",
        """
        SELECT
            r.repair_id AS "Код ремонту",
            r.repair_start_date AS "Дата початку",
            c.company_name AS "Клієнт",
            a.car_mark AS "Марка авто",
            r.repair_type AS "Тип ремонту",
            r.hourly_rate AS "Ціна години",
            r.repair_hours AS "Кількість годин",
            r.discount AS "Знижка, %"
        FROM repairs r
        JOIN cars a ON r.car_id = a.car_id
        JOIN clients c ON a.client_id = c.client_id
        WHERE r.repair_type = 'гарантійний'
        ORDER BY c.company_name;
        """,
        None,
    ),
    (
        "2. Вартість ремонту та вартість з урахуванням знижки",
        """
        SELECT
            r.repair_id AS "Код ремонту",
            c.company_name AS "Клієнт",
            a.car_mark AS "Марка авто",
            r.hourly_rate AS "Ціна години",
            r.repair_hours AS "Годин",
            ROUND(r.hourly_rate * r.repair_hours, 2) AS "Вартість без знижки",
            r.discount AS "Знижка, %",
            ROUND((r.hourly_rate * r.repair_hours) * (1 - r.discount / 100), 2)
                AS "Вартість зі знижкою"
        FROM repairs r
        JOIN cars a ON r.car_id = a.car_id
        JOIN clients c ON a.client_id = c.client_id
        ORDER BY r.repair_id;
        """,
        None,
    ),
    (
        "3. Інформація по ремонту для авто заданої марки: focus",
        """
        SELECT
            r.repair_id AS "Код ремонту",
            r.repair_start_date AS "Дата початку",
            c.company_name AS "Клієнт",
            a.car_mark AS "Марка авто",
            r.repair_type AS "Тип ремонту",
            r.hourly_rate AS "Ціна години",
            r.repair_hours AS "Годин",
            r.discount AS "Знижка, %"
        FROM repairs r
        JOIN cars a ON r.car_id = a.car_id
        JOIN clients c ON a.client_id = c.client_id
        WHERE a.car_mark = %s
        ORDER BY r.repair_start_date;
        """,
        ("focus",),
    ),
    (
        "4. Загальна сума, яку сплатив кожен клієнт",
        """
        SELECT
            c.company_name AS "Клієнт",
            ROUND(SUM((r.hourly_rate * r.repair_hours) * (1 - r.discount / 100)), 2)
                AS "Загальна сума"
        FROM clients c
        JOIN cars a ON c.client_id = a.client_id
        JOIN repairs r ON a.car_id = r.car_id
        GROUP BY c.company_name
        ORDER BY c.company_name;
        """,
        None,
    ),
    (
        "5. Кількість кожного типу ремонтів для кожного клієнта",
        """
        SELECT
            c.company_name AS "Клієнт",
            COUNT(*) FILTER (WHERE r.repair_type = 'гарантійний') AS "Гарантійний",
            COUNT(*) FILTER (WHERE r.repair_type = 'плановий') AS "Плановий",
            COUNT(*) FILTER (WHERE r.repair_type = 'капітальний') AS "Капітальний"
        FROM clients c
        JOIN cars a ON c.client_id = a.client_id
        JOIN repairs r ON a.car_id = r.car_id
        GROUP BY c.company_name
        ORDER BY c.company_name;
        """,
        None,
    ),
    (
        "6. Кількість ремонтів для кожної марки автомобіля",
        """
        SELECT
            a.car_mark AS "Марка авто",
            COUNT(r.repair_id) AS "Кількість ремонтів"
        FROM cars a
        LEFT JOIN repairs r ON a.car_id = r.car_id
        GROUP BY a.car_mark
        ORDER BY a.car_mark;
        """,
        None,
    ),
]


def format_table(headers: Sequence[str], rows: Iterable[Sequence[Any]]) -> str:
    """Форматує результат SQL-запиту у вигляді рівної консольної таблиці."""
    rows = [["" if value is None else str(value) for value in row] for row in rows]
    headers = [str(header) for header in headers]
    widths = [len(header) for header in headers]

    for row in rows:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(value))

    def make_row(values: Sequence[str]) -> str:
        return " | ".join(str(value).ljust(widths[index]) for index, value in enumerate(values))

    separator = "-+-".join("-" * width for width in widths)
    result = [make_row(headers), separator]
    result.extend(make_row(row) for row in rows)
    return "\n".join(result)


def execute_and_print(title: str, query: str, params: tuple | None = None) -> None:
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(query, params)
            rows = cur.fetchall()
            headers = [desc[0] for desc in cur.description]
            print("\n" + "=" * 110)
            print(title)
            print("=" * 110)
            print(format_table(headers, rows))
    finally:
        conn.close()


def run_all_queries() -> None:
    for title, query, params in QUERY_DEFINITIONS:
        execute_and_print(title, query, params)


if __name__ == "__main__":
    run_all_queries()
