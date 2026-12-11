import csv
import os
import random
import matplotlib.pyplot as plt

INVENTORY_FILE = "inventory.csv"          # CSV file containing current stock, price, and reorder level
DAYS_IN_WEEK = 7                          # Number of days in one simulated week (0=Sun .. 6=Sat)
TRIALS = 1000                             # Number of full weeks simulated per order choice
LIVE_BAND_MULTIPLIER = 1.6                # Demand multiplier on Friday and Saturday live-band nights
MAX_STOCKOUT_DAYS = 0.5                   # Target max average stockout days per week to count as acceptable
CHART_FILENAME = "simulation_results.png" # Stockout comparison chart saved in project root
DAY_CHART_FILENAME = "revenue_by_day.png" # Average weekly revenue by day chart
ITEM_CHART_FILENAME = "revenue_by_item.png" # Average weekly revenue by item chart


def load_simulation_inventory(filename):
    """Reads inventory rows from filename and returns a list of [item, price, qty, reorder]."""
    items = []
    if not os.path.exists(filename):
        return items

    with open(filename, mode="r", newline="", encoding="utf-8") as file:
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


def get_base_demand(item_name):
    """Return base daily demand for an item on a regular non-band day."""
    if item_name == "jello_shots":
        return random.randint(2, 12)
    elif item_name == "can_bottled_beer" or item_name == "draft_beer":
        return random.randint(2, 8)
    elif item_name == "liquor" or item_name == "liqueurs":
        return random.randint(0, 3)
    else:
        return random.randint(0, 3)


def simulate_one_week(inventory_rows, extra_order):
    """Simulate 7 days (with Fri/Sat live band) and return stockouts, day revenue, and item revenue."""
    stock_by_item = {}
    price_by_item = {}
    for row in inventory_rows:
        name = row[0]
        price_by_item[name] = row[1]
        starting_qty = row[2]
        stock_by_item[name] = starting_qty + extra_order

    stockout_days_this_week = 0
    day_revenue = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    item_revenue = {}
    for row in inventory_rows:
        item_revenue[row[0]] = 0.0

    for day in range(DAYS_IN_WEEK):
        # Day 5 = Friday, Day 6 = Saturday (live band nights)
        is_live_band_night = (day == 5 or day == 6)
        day_had_stockout = False

        for row in inventory_rows:
            name = row[0]
            demand = get_base_demand(name)
            if is_live_band_night:
                demand = int(round(demand * LIVE_BAND_MULTIPLIER))

            if demand > stock_by_item[name]:
                sold = stock_by_item[name]
                stock_by_item[name] = 0
                day_had_stockout = True
            else:
                sold = demand
                stock_by_item[name] = stock_by_item[name] - sold

            earned = sold * price_by_item[name]
            day_revenue[day] = day_revenue[day] + earned
            item_revenue[name] = item_revenue[name] + earned

        if day_had_stockout:
            stockout_days_this_week = stockout_days_this_week + 1

    return stockout_days_this_week, day_revenue, item_revenue


def simulate_choice(inventory_rows, extra_order, trials):
    """Run many 7-day trials for one extra-order option and return averages."""
    total_stockout_days = 0
    total_day_revenue = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    total_item_revenue = {}
    for row in inventory_rows:
        total_item_revenue[row[0]] = 0.0

    for trial in range(trials):
        outs, day_rev, item_rev = simulate_one_week(inventory_rows, extra_order)
        total_stockout_days = total_stockout_days + outs

        for d in range(DAYS_IN_WEEK):
            total_day_revenue[d] = total_day_revenue[d] + day_rev[d]

        for row in inventory_rows:
            name = row[0]
            total_item_revenue[name] = total_item_revenue[name] + item_rev[name]

    avg_stockouts = total_stockout_days / trials

    avg_day_revenue = []
    for d in range(DAYS_IN_WEEK):
        avg_day_revenue.append(total_day_revenue[d] / trials)

    avg_item_revenue = {}
    for row in inventory_rows:
        name = row[0]
        avg_item_revenue[name] = total_item_revenue[name] / trials

    return avg_stockouts, avg_day_revenue, avg_item_revenue


def save_simulation_chart(order_options, avg_results):
    """Save a bar chart comparing average weekly stockout days across order choices."""
    labels = []
    for qty in order_options:
        labels.append("+" + str(qty))

    plt.figure()
    plt.bar(labels, avg_results)
    plt.title("Weekly Stockout Days by Extra Order (Fri/Sat Live Band)")
    plt.xlabel("Extra Weekly Order Added per Item")
    plt.ylabel("Avg Days Out of Stock per Week")
    plt.tight_layout()
    plt.savefig(CHART_FILENAME)
    plt.close()


def save_revenue_charts(day_names, avg_day_revenue, item_names, avg_item_revenue_list):
    """Save a line chart for weekly revenue by day and a bar chart for weekly revenue by item."""
    plt.figure()
    plt.plot(day_names, avg_day_revenue, marker="o")
    plt.title("Avg Weekly Revenue by Day (Fri/Sat Live Band)")
    plt.xlabel("Day of Week")
    plt.ylabel("Average Revenue ($)")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(DAY_CHART_FILENAME)
    plt.close()

    plt.figure()
    plt.bar(item_names, avg_item_revenue_list)
    plt.xticks(rotation=25, ha="right")
    plt.title("Avg Weekly Revenue by Item")
    plt.xlabel("Inventory Item")
    plt.ylabel("Average Revenue ($)")
    plt.tight_layout()
    plt.savefig(ITEM_CHART_FILENAME)
    plt.close()


def run_simulation():
    """Compare extra weekly order options, print revenue & recommendation, and save charts."""
    inventory_rows = load_simulation_inventory(INVENTORY_FILE)
    if len(inventory_rows) == 0:
        print("\nNo inventory available in", INVENTORY_FILE, "to run weekly simulation.")
        return

    order_options = [0, 5, 10, 15, 20, 25]
    avg_results = []
    choice_day_revs = []
    choice_item_revs = []

    print("\n--- Sunrise Saloon 7-Day Stocking Simulation (Fri/Sat Live Band) ---")
    print("Simulating", TRIALS, "weeks across", len(inventory_rows), "inventory items...")
    print("Extra Order/Item   Avg Stockout Days/Week")

    for qty in order_options:
        avg_days, avg_day_rev, avg_item_rev = simulate_choice(inventory_rows, qty, TRIALS)
        avg_results.append(avg_days)
        choice_day_revs.append(avg_day_rev)
        choice_item_revs.append(avg_item_rev)
        print("      +", qty, "              ", round(avg_days, 2), sep="")

    recommended_order = -1
    chosen_index = len(order_options) - 1
    for i in range(len(order_options)):
        if avg_results[i] <= MAX_STOCKOUT_DAYS and recommended_order == -1:
            recommended_order = order_options[i]
            chosen_index = i

    print("---------------------------------------------------------------------")
    if recommended_order == -1:
        print("Recommendation: Order more than +", order_options[len(order_options) - 1], " units per item for next week.", sep="")
    else:
        print("Recommendation: Order +", recommended_order, " extra units per item at the end of the week.", sep="")

    day_names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    selected_day_rev = choice_day_revs[chosen_index]
    selected_item_rev = choice_item_revs[chosen_index]

    print("\n--- Avg Weekly Revenue by Day (Order +", order_options[chosen_index], ") ---", sep="")
    for d in range(DAYS_IN_WEEK):
        print("  ", day_names[d], ": $", round(selected_day_rev[d], 2), sep="")

    print("\n--- Avg Weekly Revenue by Item (Order +", order_options[chosen_index], ") ---", sep="")
    item_names = []
    item_rev_values = []
    for row in inventory_rows:
        name = row[0]
        rev_val = round(selected_item_rev[name], 2)
        item_names.append(name)
        item_rev_values.append(selected_item_rev[name])
        print("  ", name, ": $", rev_val, sep="")

    save_simulation_chart(order_options, avg_results)
    save_revenue_charts(day_names, selected_day_rev, item_names, item_rev_values)
    print("\nCharts saved to", CHART_FILENAME, ",", DAY_CHART_FILENAME, ", and", ITEM_CHART_FILENAME)


def run_weekly_simulation():
    """Runs the 7-day weekly stocking simulation."""
    run_simulation()