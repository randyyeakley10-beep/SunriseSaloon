# Sunrise Saloon Inventory Manager

## Business Problem
Tracking bar stock and sales on paper is slow and prone to errors. This app 
keeps inventory counts and transaction records in one place for easy management.

## Business Question
How can we optimize our weekly reorder quantities to prevent stockouts during high-volume Friday and Saturday live-band nights?

## Assumption
**Busier Friday and Saturday Nights:** Fridays and Saturdays are assumed to be busier than Sunday through Thursday due to live-band nights, applying a `1.6x` demand multiplier on those two days rather than treating daily traffic as equal all week.

## How to Run
1. Clone the repository:
   git clone [https://github.com/randyyeakley10-beep/YOUR-REPO-NAME.git](https://github.com/randyyeakley10-beep/YOUR-REPO-NAME.git)
2. cd YOUR-REPO-NAME
3. Install the libraries this app uses: pip install matplotlib
4. Run the app (use `python3` on a Mac): python main.py
5. Choose an option from the menu. Choose 7 to save and exit.
6. Open the project folder in VS Code
7. Run `main.py`
8. Choose an option from the menu

## Inventory Items

- `can_bottled_beer`
- `draft_beer`
- `liquor`
- `liqueurs`
- `fruit`
- `jello_shots`

## Menu Options
1. View inventory
2. Add or restock an item
3. Record a sale
4. Show low-stock alerts
5. Sales report with charts
6. Run 7-day weekly order simulation
7. Save and exit
8. Concert planning

## Sales Reports and Charts
Running option 5 generates a text sales summary from recorded transactions along with historical charts saved in the project folder:

**Historical Revenue by Item (`revenue_by_item_30_days.png`)**: Compares recorded sales revenue across menu items so management can see which drinks or bar items generate the most money.
  ![Sunrise Saloon Historical Revenue by Item](revenue_by_item_30_days.png)

**Historical Daily Sales Revenue (`revenue_by_day_30_days.png`)**: Tracks recorded sales revenue by date to show busier versus slower days for shift and stock planning.
  ![Sunrise Saloon Historical Daily Sales Revenue](revenue_by_day_30_days.png)

## 7-Day Weekly Stocking Simulation (Option 6)
Running option 6 simulates **1,000 weeks** (7 days per week, Sunday through Saturday) across all inventory items to test how many extra units per item should be ordered at the end of the week. Friday and Saturday nights apply a **1.6x live-band demand multiplier** to reflect weekend crowd surges.

### Simulation Results & Charts
**Weekly Stockout Days by Extra Order (`simulation_results_weekly_stockout_days.png`)**: Compares average stockout days per week across six extra-order options (`+0`, `+5`, `+10`, `+15`, `+20`, `+25`). Ordering **`+15` extra units per item** drops average weekly stockouts below the `0.5`-day target (from ~2.0+ days at `+0` down to ~0.3 days at `+15`).
  ![Weekly Stockout Days by Extra Order](simulation_results_weekly_stockout_days.png)

**Simulated Weekly Revenue by Day (`revenue_by_day_7_days.png`)**: Shows projected average daily revenue from Sunday through Saturday under the recommended order level, highlighting the Friday and Saturday live-band revenue spikes.
  ![Simulated Weekly Revenue by Day](revenue_by_day_7_days.png)

**Simulated Weekly Revenue by Item (`revenue_by_item_7_days.png`)**: Compares projected average weekly revenue across each inventory item under the recommended weekly restock plan.
  ![Simulated Weekly Revenue by Item](revenue_by_item_7_days.png)

### Key Trade-Offs & Assumptions
* **Stockout vs. Overstock Trade-Off:** Ordering `+20` or `+25` extra units per item pushes stockout days near zero, but ties up extra cash and cooler/shelf space. Ordering `+15` extra units per item hits the sweet spot of keeping stockouts under half a day per week without excessive over-ordering.
* **Modeling Assumptions:** Each simulated week starts with current `inventory.csv` quantities plus the tested extra order; regular days draw random item-specific demand, Friday and Saturday multiply demand by `1.6x`, and any day where at least one item runs out counts as a stockout day.

## Files
- `main.py` - runs the menu loop and connects the app modules
- `inventory_data.py` - loads, saves, views, updates, and records inventory and sales data
- `reports.py` - generates the sales text report and historical matplotlib charts
- `simulation.py` - runs the 7-day weekly demand simulation (with Fri/Sat live-band multiplier) and generates weekly simulation charts
- `inventory.csv` - bar item stock data
- `sales.csv` - recorded sales transactions
- `simulation_results_weekly_stockout_days.png` - bar chart comparing average weekly stockout days across extra-order levels
- `revenue_by_day_7_days.png` - line chart of simulated average weekly revenue by day (Sun–Sat)
- `revenue_by_item_7_days.png` - bar chart of simulated average weekly revenue by item
- `revenue_by_day_30_days.png` - line chart of historical daily sales revenue
- `revenue_by_item_30_days.png` - bar chart of historical revenue by item

## Author
Randy Yeakley
