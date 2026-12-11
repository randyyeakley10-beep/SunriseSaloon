import csv
import os
import matplotlib.pyplot as plt


def create_sales_charts(rows):
    """Aggregates sales rows by item and date and saves historical revenue charts."""
    revenue_by_item = {}
    revenue_by_day = {}

    for row in rows:
        day = row[0].strip()
        item = row[1].strip()
        amount = float(row[3].strip())

        if item in revenue_by_item:
            revenue_by_item[item] = revenue_by_item[item] + amount
        else:
            revenue_by_item[item] = amount

        if day in revenue_by_day:
            revenue_by_day[day] = revenue_by_day[day] + amount
        else:
            revenue_by_day[day] = amount

    # Chart 1: Revenue by Item
    item_names = []
    item_totals = []
    for item in revenue_by_item:
        item_names.append(item)
        item_totals.append(round(revenue_by_item[item], 2))

    plt.figure(figsize=(8, 5))
    plt.bar(item_names, item_totals)
    plt.title("Sunrise Saloon Revenue by Item (Nov 2026)")
    plt.xlabel("Item")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig("revenue_by_item.png")
    plt.close()

    # Chart 2: Revenue by Day
    day_names = []
    day_totals = []
    for day in sorted(revenue_by_day):
        day_names.append(day)
        day_totals.append(round(revenue_by_day[day], 2))

    plt.figure(figsize=(8, 5))
    plt.plot(day_names, day_totals, marker="o")
    plt.title("Sunrise Saloon Daily Sales Revenue (Nov 2026)")
    plt.xlabel("Date")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig("revenue_by_day.png")
    plt.close()

    print("Charts saved: revenue_by_item.png and revenue_by_day.png")


def sales_report():
    """Reads sales.csv, prints summary metrics and item totals, and generates sales charts."""
    if not os.path.exists("sales.csv"):
        print("\nNo sales recorded yet.")
        return

    with open("sales.csv", mode="r", newline="") as file:
        reader = csv.reader(file)
        rows = []
        for row in reader:
            if len(row) >= 4:
                rows.append(row)

    if len(rows) == 0:
        print("\nNo sales recorded yet.")
        return

    total_sales = len(rows)
    total_units = 0
    total_revenue = 0.0
    totals_by_item = {}

    for row in rows:
        item = row[1].strip()
        qty = int(float(row[2].strip()))
        amount = float(row[3].strip())

        total_units = total_units + qty
        total_revenue = total_revenue + amount

        if item in totals_by_item:
            totals_by_item[item] = totals_by_item[item] + amount
        else:
            totals_by_item[item] = amount

    avg_sale = total_revenue / total_sales

    top_item = ""
    top_amount = -1.0
    for item in totals_by_item:
        if totals_by_item[item] > top_amount:
            top_amount = totals_by_item[item]
            top_item = item

    print("\n--- Sunrise Saloon Sales Report ---")
    print("Transactions recorded:", total_sales)
    print("Total units sold:     ", total_units)
    print("Total revenue:         $", round(total_revenue, 2), sep="")
    print("Average sale:          $", round(avg_sale, 2), sep="")
    print("Top item by revenue:   ", top_item, " ($", round(top_amount, 2), ")", sep="")

    print("\nRevenue by item:")
    for item in totals_by_item:
        print("  ", item, ": $", round(totals_by_item[item], 2), sep="")

    create_sales_charts(rows)