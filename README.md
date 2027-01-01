# Wholesale Pump & Hardware Sales & Inventory Analytics

An end-to-end Data Analytics project analyzing sales, inventory health, seasonal demand, and dealer credit aging for a regional submersible pump and hardware wholesale distributor in Punjab.

## Business Objectives
- Identify fast-moving vs. slow-moving/dead-stock SKUs to free up working capital.
- Track seasonal demand trends across agricultural sowing cycles.
- Monitor dealer payment delays using a 30/60/90-day credit aging tracker.

## Tech Stack
- **Python (Pandas, NumPy):** Synthetic dataset generation, data cleaning, duplicate removal, and GST calculation.
- **MySQL:** Relational database schema (4 normalized tables), JOINs, CTEs, and Window Functions.
- **Power BI (Power Query, DAX):** Interactive 2-page dashboard for revenue, margins, stock-out alerts, and payment aging.

## Project Workflow
1. **Data Generation & Cleaning (`generate_and_clean_data.py`):** Generates 15,000+ transaction records across 120+ SKUs, introduces realistic messy data (missing dates, duplicates), cleans them, and exports normalized CSVs.
2. **Database & SQL Analysis (`sql_queries.sql`):** Loads data into MySQL (`products`, `dealers`, `orders`, `inventory`) and runs analytical queries for monthly growth, dead stock, and overdue receivables.
3. **Dashboarding (`dax_measures.txt`):** Key DAX measures powering KPI cards, margin analysis, and stock-out risk tables in Power BI.

## Dashboard Preview
![Sales & Seasonal Trends](dashboard_page1.png)
![Inventory & Dealer Risk](dashboard_page2.png)
