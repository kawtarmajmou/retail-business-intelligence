"""Generate a reproducible synthetic retail dataset."""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
random.seed(42)

SEGMENTS = ["Regular", "Premium", "Student", "Business"]
REGIONS = ["Casablanca-Settat", "Rabat-Sale-Kenitra", "Fes-Meknes", "Marrakech-Safi", "Souss-Massa"]
PRODUCTS = [
    ("Wireless Headphones", "Electronics", 180, 349), ("Smartphone Case", "Electronics", 25, 79),
    ("Laptop Stand", "Electronics", 90, 189), ("Running Shoes", "Fashion", 220, 449),
    ("Cotton Hoodie", "Fashion", 110, 249), ("Sunglasses", "Fashion", 60, 159),
    ("Coffee Maker", "Home", 240, 499), ("Desk Lamp", "Home", 70, 169),
    ("Yoga Mat", "Sports", 55, 139), ("Water Bottle", "Sports", 30, 89),
    ("Skincare Set", "Beauty", 95, 229), ("Hair Dryer", "Beauty", 130, 279),
]
MONTHS = [f"2026-{m:02d}" for m in range(1, 13)]


def write_csv(name, header, rows):
    with (ROOT / "data" / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    customers = [(i, random.choices(SEGMENTS, weights=[45, 20, 25, 10])[0],
                  random.choice(REGIONS), random.choice(MONTHS[:6])) for i in range(1, 301)]
    products = [(i, name, cat, cost, price) for i, (name, cat, cost, price) in enumerate(PRODUCTS, 1)]
    orders = []
    for order_id in range(1, 1501):
        month = random.choices(MONTHS, weights=[6,6,7,7,8,8,9,9,10,11,13,14])[0]
        orders.append((order_id, random.randint(1, 300), random.randint(1, len(PRODUCTS)),
                       month, random.choices([1,2,3], weights=[70,22,8])[0],
                       random.choices([0,0.05,0.10,0.15,0.20], weights=[45,25,18,8,4])[0]))
    write_csv("customers.csv", ["customer_id","segment","region","signup_month"], customers)
    write_csv("products.csv", ["product_id","product_name","category","unit_cost","unit_price"], products)
    write_csv("orders.csv", ["order_id","customer_id","product_id","order_month","quantity","discount_rate"], orders)
    print(f"Generated {len(customers)} customers, {len(products)} products, {len(orders)} orders")


if __name__ == "__main__":
    main()
