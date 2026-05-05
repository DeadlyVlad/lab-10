from init_db import init_database
from queries import run_all_queries
from show_db import print_all_tables


def main() -> None:
    print("Лабораторна робота №10. Робота з БД. Варіант 5: Авто майстерня Ford")
    init_database()
    print_all_tables()
    run_all_queries()


if __name__ == "__main__":
    main()
