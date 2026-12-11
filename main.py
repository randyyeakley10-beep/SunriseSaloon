from inventory_data import low_stock_alerts
from inventory_data import load_inventory
from inventory_data import save_inventory
from inventory_data import view_inventory
from inventory_data import add_or_update_item
from inventory_data import record_sale
from reports import sales_report
from simulation import run_simulation


def show_menu():
    """Prints the main Sunrise Saloon Inventory Manager menu options."""
    print("\n--- SUNRISE SALOON INVENTORY MENU ---")
    print("1. View inventory")
    print("2. Add or restock an item")
    print("3. Record a sale")
    print("4. Show low-stock alerts")
    print("5. Sales report with charts")
    print("6. Run 7-day weekly order simulation")
    print("7. Save and exit")
    print("8. Concert planning")


def main():
    """Loads inventory data and runs the main menu loop until the user exits."""
    inventory = load_inventory()

    while True:
        show_menu()
        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            view_inventory(inventory)
        elif choice == "2":
            add_or_update_item(inventory)
        elif choice == "3":
            record_sale(inventory)
        elif choice == "4":
            low_stock_alerts(inventory)
        elif choice == "5":
            sales_report()
        elif choice == "6":
            run_simulation()
        elif choice == "7":
            save_inventory(inventory)
            print("\nSaving data and exiting... Cheers!")
            break
        elif choice == "8":
            print("\n[Coming soon] Concert planning feature will be available soon.")
        else:
            print("\nInvalid choice. Please type a number between 1 and 8.")


main()