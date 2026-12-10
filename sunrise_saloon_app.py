import matplotlib.pyplot as plt
import csv
import os

def load_inventory():
    """Reads inventory.csv and returns an inventory dictionary with price, qty, and reorder."""
    inventory = {}
    file = open("inventory.csv", "r")
    next(file)
    for line in file:
        parts = line.strip().split(",")
        if len(parts) == 4:
            item_name = parts[0]
            price = float(parts[1])
            qty = int(parts[2])
            reorder = int(parts[3])
            inventory[item_name] = {"price": price, "qty": qty, "reorder": reorder}
    file.close()
    return inventory

def save_inventory(inventory):
    """Writes the current inventory dictionary back to inventory.csv."""
    file = open("inventory.csv", "w")
    file.write("item,price,qty,reorder\n")
    for item, details in inventory.items():
        line = item + "," + str(details["price"]) + "," + str(details["qty"]) + "," + str(details["reorder"]) + "\n"
        file.write(line)
    file.close()

inventory = load_inventory()

def show_menu():
    print("\n--- SUNRISE SALOON INVENTORY MENU ---")
    print("1. View inventory")
    print("2. Add or restock an item")
    print("3. Record a sale")
    print("4. Show low-stock alerts")
    print("5. Sales report with charts")
    print("6. Run 30-day simulation")
    print("7. Save and exit")

def view_inventory(inv):
    print("\n--- CURRENT INVENTORY ---")
    for item, details in inv.items():
        print("Item: " + item)
        print("  Price: $" + str(details["price"]))
        print("  Quantity: " + str(details["qty"]))
        print("  Reorder Threshold: " + str(details["reorder"]))
        print("-" * 30)

def add_or_update_item(inv):
    item_name = input("Enter the item name (e.g., can_bottled_beer, liqueurs): ").strip().lower()
    if item_name == "":
        print("Item name cannot be blank.")
        return

    while True:
        price_input = input("Enter price ($): ").strip()
        # Checks if it's a valid number with an optional single decimal point
        if price_input.replace(".", "", 1).isdigit() and price_input.count(".") <= 1:
            price = float(price_input)
            break
        print("Invalid input. Please enter a valid number for the price.")

    while True:
        qty_input = input("Enter quantity: ").strip()
        if qty_input.isdigit():
            qty = int(qty_input)
            break
        print("Invalid input. Please enter a whole number for the quantity.")

    while True:
        reorder_input = input("Enter reorder threshold: ").strip()
        if reorder_input.isdigit():
            reorder = int(reorder_input)
            break
        print("Invalid input. Please enter a whole number for the reorder threshold.")

    if item_name in inv:
        inv[item_name]["price"] = price
        inv[item_name]["qty"] = qty
        inv[item_name]["reorder"] = reorder
        print("Successfully updated " + item_name + "!")
    else:
        inv[item_name] = {"price": price, "qty": qty, "reorder": reorder}
        print("Successfully added new item: " + item_name + "!")

def record_sale(inv):
    print("\n--- RECORD A SALE ---")
    item_name = input("Enter the item name being sold (e.g., can_bottled_beer): ").strip().lower()
    
    if item_name not in inv:
        print("Error: That item does not exist in inventory.")
        return

    while True:
        qty_input = input("Enter quantity sold: ").strip()
        if qty_input.isdigit():
            qty_sold = int(qty_input)
            break
        print("Invalid input. Please enter a whole number.")

    current_qty = inv[item_name]["qty"]
    if qty_sold > current_qty:
        print("Error: Not enough stock! Current quantity available is " + str(current_qty) + ".")
        return
    
    inv[item_name]["qty"] = current_qty - qty_sold
    
    total_price = qty_sold * inv[item_name]["price"]

    file = open("sales.csv", "a")
    file.write("2026-11-15," + item_name + "," + str(qty_sold) + "," + str(total_price) + "\n")
    file.close()

    print("Successfully recorded sale of " + str(qty_sold) + " " + item_name + "(s)! Total: $" + str(total_price))

def create_sales_charts(rows):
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

def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            view_inventory(inventory)
        elif choice == "2":
            add_or_update_item(inventory)
        elif choice == "3":
            record_sale(inventory)
        elif choice == "4":
            print("\n[Coming soon] Low-stock alerts feature will be available next week.")
        elif choice == "5":
            sales_report()
        elif choice == "6":
            print("\n[Coming soon] 30-day simulation feature will be available next week.")
        elif choice == "7":
            save_inventory(inventory)
            print("\nSaving data and exiting... Cheers!")
            break
        else:
            print("\nInvalid choice. Please type a number between 1 and 7.")

main()

