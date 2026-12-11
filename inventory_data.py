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


def view_inventory(inv):
    """Prints all inventory items along with price, quantity, and reorder threshold."""
    print("\n--- CURRENT INVENTORY ---")
    for item, details in inv.items():
        print("Item: " + item)
        print("  Price: $" + str(details["price"]))
        print("  Quantity: " + str(details["qty"]))
        print("  Reorder Threshold: " + str(details["reorder"]))
        print("-" * 30)


def add_or_update_item(inv):
    """Adds a new item to inventory or updates price, quantity, and reorder threshold for an existing item."""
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
    """Deducts sold quantity from inventory and appends the sale record to sales.csv."""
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


def low_stock_alerts(inv):
    """Displays items at or below their reorder threshold, flagging zero stock as out of stock."""
    print("\n--- LOW-STOCK ALERTS ---")
    found_low = False

    for item, details in inv.items():
        qty = details["qty"]
        reorder = details["reorder"]

        if qty <= reorder:
            found_low = True
            if qty == 0:
                status = "OUT OF STOCK"
            else:
                status = "LOW STOCK"
            print("  ", status, " - ", item, ": qty ", qty, " (reorder at ", reorder, ")", sep="")

    if not found_low:
        print("All items are above their reorder thresholds.")