"""Load the synthetic data into SQLite and write a management summary."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(conn, table, filename):
    with (ROOT / "data" / filename).open(newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header, data = rows[0], rows[1:]
    placeholders = ",".join("?" * len(header))
    conn.executemany(f"INSERT INTO {table} ({','.join(header)}) VALUES ({placeholders})", data)


def money(value):
    return f"{value:,.0f} MAD"


def main():
    conn = sqlite3.connect(":memory:")
    conn.executescript((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))
    load(conn, "customers", "customers.csv")
    load(conn, "products", "products.csv")
    load(conn, "orders", "orders.csv")
    queries = [q.strip() for q in (ROOT / "sql" / "kpi_queries.sql").read_text(encoding="utf-8").split(";") if "SELECT" in q]
    monthly, categories, segments, regions, repeat = [conn.execute(q).fetchall() for q in queries]
    total_revenue = sum(row[2] for row in monthly)
    total_orders = sum(row[1] for row in monthly)
    best_month = max(monthly, key=lambda r: r[2])
    top_category = categories[0]
    top_segment = segments[0]
    top_region = regions[0]
    lines = [
        "# Retail Sales Summary", "",
        "Generated from the synthetic dataset in `data/` (fixed seed, reproducible).", "",
        f"- Total orders: **{total_orders}**",
        f"- Total revenue: **{money(total_revenue)}**",
        f"- Average order value: **{money(total_revenue / total_orders)}**",
        f"- Best month: **{best_month[0]}** with {money(best_month[2])}",
        f"- Repeat customers: **{repeat[0][0]}** of 300", "",
        "## Category performance", "",
        "| Category | Units | Revenue | Margin |", "|---|---:|---:|---:|",
    ]
    lines += [f"| {c} | {u} | {money(r)} | {money(m)} |" for c, u, r, m in categories]
    lines += ["", "## Customer segments", "", "| Segment | Customers | Orders | Revenue |", "|---|---:|---:|---:|"]
    lines += [f"| {s} | {c} | {o} | {money(r)} |" for s, c, o, r in segments]
    lines += ["", "## Regions", "", "| Region | Orders | Revenue | Avg discount |", "|---|---:|---:|---:|"]
    lines += [f"| {r} | {o} | {money(rev)} | {d:.1%} |" for r, o, rev, d in regions]
    lines += ["", "## Recommendations", "",
              f"1. Protect {top_category[0]} availability in peak months; it is the largest revenue category.",
              f"2. Build a loyalty offer for the {top_segment[0]} segment, the highest-value group.",
              f"3. Replicate what works in {top_region[0]} before expanding discount campaigns elsewhere.",
              "4. Cap discounts above 15% unless margin after discount stays positive."]
    report = ROOT / "reports" / "sales_summary.md"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
