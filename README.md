# E-Commerce Analytics Pipeline

A end-to-end data engineering pipeline that ingests raw e-commerce data, transforms it into an analytical model, and serves business insights through an interactive dashboard.

## Pipeline Architecture

```
CSV Files → ingest.py → DuckDB → SQLMesh (Staging → Marts) → Streamlit Dashboard
```

## Stack

| Layer | Tool |
|---|---|
| Ingestion | Python + CSV files |
| Storage | DuckDB |
| Transformation | SQLMesh |
| Serving | Streamlit |

## Project Structure

```
Ecommerce_Analytics/
├── data/
│   └── raw/
│       ├── customers.csv      # 100 customers
│       ├── products.csv       # 50 products
│       └── orders.csv         # 500 orders
├── models/
│   ├── staging/
│   │   ├── stg_customers.sql  # Clean customer data
│   │   ├── stg_products.sql   # Clean product data
│   │   └── stg_orders.sql     # Clean order data
│   └── marts/
│       ├── fct_orders.sql     # Orders fact table with revenue
│       ├── dim_customers.sql  # Customer dimension
│       └── dim_products.sql   # Product dimension
├── generate_data.py           # Generates synthetic CSV data
├── ingest.py                  # Loads CSVs into DuckDB
├── app.py                     # Streamlit dashboard
├── config.yaml                # SQLMesh configuration
└── requirements.txt           # Python dependencies
```

## Data Model

```
dim_customers        dim_products
      \                  /
       \                /
        fct_orders ────
```

- `fct_orders` — one row per order, with computed revenue (quantity × price)
- `dim_customers` — customer details (city, segment)
- `dim_products` — product details (category, price)

## Dashboard Features

- **Total Revenue** — sum of all completed and delivered orders
- **Revenue by Category** — bar chart comparing Electronics, Clothing, Food, Home, Sports
- **Monthly Sales Trend** — line chart showing revenue over time
- **Top 10 Customers by LTV** — ranked by lifetime value
- **Revenue by City** — geographic breakdown across Moroccan cities

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/SouhailBourhim/ECOMMERCE_ANALYTICS.git
cd ECOMMERCE_ANALYTICS
```

### 2. Create a virtual environment
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install duckdb sqlmesh streamlit pandas python-dotenv
```

### 3. Generate the data
```bash
python generate_data.py
```

### 4. Ingest into DuckDB
```bash
python ingest.py
```

### 5. Run SQLMesh transformations
```bash
sqlmesh plan
```

### 6. Launch the dashboard
```bash
.venv/bin/streamlit run app.py
```

## What I Learned

- Flat file ingestion with Python and DuckDB
- Dimensional modeling — fact and dimension tables (Kimball pattern)
- SQL transformation layers with SQLMesh (staging → marts)
- Building analytical dashboards with Streamlit
- End-to-end data engineering lifecycle

## Author

Souhail Bourhim — Engineering Student at INPT, Smart-ICT track