-- 1. Усі гарантійні ремонти, відсортовані за назвою клієнта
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

-- 2. Вартість ремонту та вартість з урахуванням знижки
SELECT
    r.repair_id AS "Код ремонту",
    c.company_name AS "Клієнт",
    a.car_mark AS "Марка авто",
    r.hourly_rate AS "Ціна години",
    r.repair_hours AS "Годин",
    ROUND(r.hourly_rate * r.repair_hours, 2) AS "Вартість без знижки",
    r.discount AS "Знижка, %",
    ROUND((r.hourly_rate * r.repair_hours) * (1 - r.discount / 100), 2) AS "Вартість зі знижкою"
FROM repairs r
JOIN cars a ON r.car_id = a.car_id
JOIN clients c ON a.client_id = c.client_id
ORDER BY r.repair_id;

-- 3. Інформація по ремонту для всіх авто заданої марки, приклад: focus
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
WHERE a.car_mark = 'focus'
ORDER BY r.repair_start_date;

-- 4. Загальна сума, яку сплатив кожен клієнт
SELECT
    c.company_name AS "Клієнт",
    ROUND(SUM((r.hourly_rate * r.repair_hours) * (1 - r.discount / 100)), 2) AS "Загальна сума"
FROM clients c
JOIN cars a ON c.client_id = a.client_id
JOIN repairs r ON a.car_id = r.car_id
GROUP BY c.company_name
ORDER BY c.company_name;

-- 5. Кількість кожного типу ремонтів для кожного клієнта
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

-- 6. Кількість ремонтів для кожної марки автомобіля
SELECT
    a.car_mark AS "Марка авто",
    COUNT(r.repair_id) AS "Кількість ремонтів"
FROM cars a
LEFT JOIN repairs r ON a.car_id = r.car_id
GROUP BY a.car_mark
ORDER BY a.car_mark;
