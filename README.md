# E-Commerce Sales Analysis

MySQL 8.0+ SQL analysis project with an interactive [Streamlit](https://streamlit.io/) dashboard.

## Project Structure
- `sql/ecommerce_sales_analysis.sql` — Schema, sample data, view, and analysis queries
- `app.py` — Streamlit dashboard reading from the `sales` view in MySQL
- `requirements.txt` — Python dependencies

## Setup
1. Load the SQL script into MySQL (`ecommerce_project` database).
2. Install dependencies: `pip install -r requirements.txt`
3. Run the dashboard: `MYSQL_PASSWORD=your_password streamlit run app.py`
