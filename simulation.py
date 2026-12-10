import csv
import os
import random


def load_simulation_inventory(filename):
    items = []
    if not os.path.exists(filename):
        return items

    with open(filename, mode="r", newline="") as file:
        reader = csv.reader(file)
        header_skipped = False
        for row in reader:
            if len(row) < 4:
                continue
            first_col = row[0].strip().lower()
            if not header_skipped and first_col == "item":
                header_skipped = True
                continue
            item_name = row[0].strip()
            price = float(row[1].strip())
            qty = int(float(row[2].strip()))
            reorder = int(float(row[3].strip()))
            items.append([item_name, price, qty, reorder])

    return items


def run_thirty_day_simulation():
    inventory_rows = load_simulation_inventory("inventory.csv")
    if len(inventory_rows) == 0:
        print("\nNo inventory available to run simulation.")
        return

    sim_stock = {}
    par_level = {}
    sim_prices = {}
    sim_reorder = {}
    sim_units_sold = {}
    sim_revenue = {}
    low_stock_days = {}
    stockout_days = {}

    for row in inventory_rows:
        name = row[0]
        sim_prices[name] = row[1]
        sim_stock[name] = row[2]
        par_level[name] = row[2]
        sim_reorder[name] = row[3]
        sim_units_sold[name] = 0
        sim_revenue[name] = 0.0
        low_stock_days[name] = 0
        stockout_days[name] = 0

    friday_deliveries = 0

    for day in range(1, 31):
        # Restock to starting par level every Friday (days 5, 12, 19, 26)
        if day % 7 == 5:
            friday_deliveries = friday_deliveries + 1
            for row in inventory_rows:
                name = row[0]
                if sim_stock[name] < par_level[name]:
                    sim_stock[name] = par_level[name]

        for row in inventory_rows:
            name = row[0]
            price = sim_prices[name]

            if name == "jello_shots":
                demand = random.randint(2, 18)
            elif name == "can_bottled_beer" or name == "draft_beer":
                demand = random.randint(2, 10)
            elif name == "liquor" or name == "liqueurs":
                demand = random.randint(0, 3)
            else:
                demand = random.randint(0, 3)

            if demand > sim_stock[name]:
                sold = sim_stock[name]
                stockout_days[name] = stockout_days[name] + 1
            else:
                sold = demand

            sim_stock[name] = sim_stock[name] - sold
            sim_units_sold[name] = sim_units_sold[name] + sold
            sim_revenue[name] = sim_revenue[name] + (sold * price)

            if sim_stock[name] <= sim_reorder[name]:
                low_stock_days[name] = low_stock_days[name] + 1

    total_sim_units = 0
    total_sim_revenue = 0.0

    print("\n--- Sunrise Saloon 30-Day Simulation (Friday Restocks) ---")
    print("Scheduled Friday deliveries:", friday_deliveries)
    for row in inventory_rows:
        name = row[0]
        units = sim_units_sold[name]
        rev = round(sim_revenue[name], 2)
        low_days = low_stock_days[name]
        outs = stockout_days[name]
        end_stock = sim_stock[name]

        total_sim_units = total_sim_units + units
        total_sim_revenue = total_sim_revenue + sim_revenue[name]

        print(
            "  ",
            name,
            ": ",
            units,
            " sold | $",
            rev,
            " | low-stock days: ",
            low_days,
            " | stockout days: ",
            outs,
            " | end stock: ",
            end_stock,
            sep="",
        )

    print("----------------------------------------------------------")
    print("Total 30-day units sold:", total_sim_units)
    print("Projected 30-day revenue: $", round(total_sim_revenue, 2), sep="")