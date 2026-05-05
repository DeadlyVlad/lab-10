DROP TABLE IF EXISTS repairs CASCADE;
DROP TABLE IF EXISTS cars CASCADE;
DROP TABLE IF EXISTS clients CASCADE;

CREATE TABLE clients (
    client_id SERIAL PRIMARY KEY,
    company_name VARCHAR(100) NOT NULL UNIQUE,
    bank_account VARCHAR(29) NOT NULL UNIQUE CHECK (bank_account ~ '^UA[0-9]{27}$'),
    phone VARCHAR(20) NOT NULL CHECK (phone ~ '^\+380\([0-9]{2}\)[0-9]{3}-[0-9]{2}-[0-9]{2}$'),
    contact_person VARCHAR(100) NOT NULL,
    address TEXT NOT NULL
);

CREATE TABLE cars (
    car_id SERIAL PRIMARY KEY,
    car_mark VARCHAR(20) NOT NULL CHECK (car_mark IN ('fiesta', 'focus', 'fusion', 'mondeo')),
    new_car_price NUMERIC(12, 2) NOT NULL CHECK (new_car_price > 0),
    client_id INTEGER NOT NULL REFERENCES clients(client_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE repairs (
    repair_id SERIAL PRIMARY KEY,
    repair_start_date DATE NOT NULL,
    car_id INTEGER NOT NULL REFERENCES cars(car_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    repair_type VARCHAR(20) NOT NULL CHECK (repair_type IN ('гарантійний', 'плановий', 'капітальний')),
    hourly_rate NUMERIC(10, 2) NOT NULL CHECK (hourly_rate >= 0),
    discount NUMERIC(5, 2) NOT NULL DEFAULT 0 CHECK (discount >= 0 AND discount <= 10),
    repair_hours INTEGER NOT NULL CHECK (repair_hours > 0)
);
