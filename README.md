# Лабораторна робота №10 — Робота з БД

**Варіант 5:** Авто майстерня Ford.

Проєкт створює базу даних PostgreSQL у Docker, таблиці `clients`, `cars`, `repairs`, заповнює їх даними та виводить у консоль структуру таблиць, дані й результати SQL-запитів.

## Склад проєкту

```text
lab10_ford_workshop/
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── src/
    ├── db.py
    ├── init_db.py
    ├── show_db.py
    ├── queries.py
    └── main.py
```

## Запуск

1. Встановити залежності Python:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Запустити контейнери PostgreSQL та pgAdmin:

```bash
docker compose up -d
```

3. Створити БД, таблиці, дані та виконати запити:

```bash
python src/main.py
```

## Підключення до pgAdmin

Відкрити в браузері:

```text
http://localhost:5050
```

Дані входу до pgAdmin:

```text
Email: admin@gmail.com
Password: admin
```

Дані для реєстрації сервера PostgreSQL у pgAdmin:

```text
Host name/address: postgres
Port: 5432
Maintenance database: postgres
Username: postgres
Password: postgres
```

Назва створеної бази даних:

```text
ford_workshop
```

## SQL-запити, які реалізовано

1. Відобразити інформацію про всі гарантійні ремонти. Відсортувати назви клієнтів за алфавітом.
2. Порахувати вартість ремонту та вартість з урахуванням знижки для кожного автомобіля.
3. Відобразити інформацію по ремонту для всіх авто заданої марки.
4. Порахувати загальну суму, яку сплатив кожен клієнт.
5. Порахувати кількість кожного типу ремонтів для кожного клієнта.
6. Порахувати кількість ремонтів для кожної марки автомобіля.

## Команди для GitHub

```bash
git init
git add .
git commit -m "Lab 10 Ford workshop database"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/lab10_ford_workshop.git
git push -u origin main
```
