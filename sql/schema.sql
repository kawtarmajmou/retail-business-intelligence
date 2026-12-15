CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    segment TEXT NOT NULL,
    region TEXT NOT NULL,
    signup_month TEXT NOT NULL
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    unit_cost REAL NOT NULL,
    unit_price REAL NOT NULL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    product_id INTEGER NOT NULL REFERENCES products(product_id),
    order_month TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    discount_rate REAL NOT NULL
);
