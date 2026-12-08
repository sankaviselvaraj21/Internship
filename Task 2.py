import csv
import os
from collections import defaultdict

# Create sample dataset if it doesn't exist
file_name = "sales_data.csv"

if not os.path.exists(file_name):
    data = [
        ["Date", "Product", "City", "Sales"],
        ["2026-01-05", "Laptop", "Chennai", 50000],
        ["2026-01-10", "Mobile", "Madurai", 20000],
        ["2026-02-05", "Laptop", "Chennai", 60000],
        ["2026-02-12", "Tablet", "Coimbatore", 15000],
        ["2026-03-03", "Mobile", "Chennai", 25000],
        ["2026-03-15", "Laptop", "Madurai", 55000],
        ["2026-04-10", "Tablet", "Chennai", 18000],
        ["2026-04-20", "Mobile", "Coimbatore", 22000],
        ["2026-05-05", "Laptop", "Coimbatore", 65000],
        ["2026-05-15", "Mobile", "Madurai", 30000]
    ]

    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)

# Read dataset
sales = []

with open(file_name, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            row["Sales"] = float(row["Sales"])
            sales.append(row)
        except (ValueError, KeyError):
            continue

if not sales:
    print("No valid sales data found.")
    raise SystemExit

# Total sales
total_sales = sum(row["Sales"] for row in sales)

print("\n===== SALES DATA ANALYSIS =====")
print("Total Sales:", total_sales)

# Monthly sales
monthly_sales = defaultdict(float)

for row in sales:
    month = row["Date"][:7]
    monthly_sales[month] += row["Sales"]

print("\nMonthly Sales:")

for month, amount in sorted(monthly_sales.items()):
    print(month, ":", amount)

# Product performance
product_sales = defaultdict(float)

for row in sales:
    product_sales[row["Product"]] += row["Sales"]

print("\nProduct Performance:")

for product, amount in sorted(
    product_sales.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(product, ":", amount)

# City performance
city_sales = defaultdict(float)

for row in sales:
    city_sales[row["City"]] += row["Sales"]

print("\nSales By City:")

for city, amount in sorted(
    city_sales.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(city, ":", amount)

# Best-selling product
best_product = max(product_sales, key=product_sales.get)

print("\nBest Selling Product:", best_product)

# Best sales city
best_city = max(city_sales, key=city_sales.get)

print("Top Sales City:", best_city)

print("\n===== ANALYSIS COMPLETED =====")