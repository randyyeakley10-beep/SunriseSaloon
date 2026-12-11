# Sunrise Saloon Inventory Manager

## Business Problem
Tracking bar stock and sales on paper is slow and prone to errors. This app 
keeps inventory counts and transaction records in one place for easy management.

## Business Question
How can we optimize our reorder points to prevent stockouts during high-volume weekend
rushes and special events?

## How to Run
1. Open the project folder in VS Code
2. Run `main.py`
3. Choose an option from the menu

## Menu Options
1. View inventory
2. Add or restock an item
3. Record a sale
4. Show low-stock alerts
5. Sales report with charts
6. Run 30-day simulation
7. Save and exit
8. Concert planning

## Reports and Charts
Running option 5 generates a text sales summary along with two charts saved in the project folder:

**Revenue by Item (`revenue_by_item.png`)**: Compares total sales revenue across menu items so management can see which drinks or bar items generate the most money.
  ![Sunrise Saloon Revenue by Item](revenue_by_item.png)

**Daily Sales Revenue (`revenue_by_day.png`)**: Tracks total sales revenue by date to show busier versus slower days for shift and stock planning.
  ![Sunrise Saloon Daily Sales Revenue](revenue_by_day.png)

## Files
-`main.py` - runs the menu loop and connects the app modules
-`inventory_data.py` - loads, saves, views, updates, and records inventory and sales data
-`reports.py` - generates the sales text report and matplotlib charts
-`simulation.py` - runs the 30-day demand simulation with Friday restocks
-`inventory.csv` - bar item stock data
-`sales.csv` - recorded sales transactions
-`revenue_by_item.png` - bar chart of revenue by item
-`revenue_by_day.png` - line chart of daily sales revenue

## Author
Randy Yeakley
