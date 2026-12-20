# Retail Sales & Customer Intelligence

An end-to-end Python, SQLite and Streamlit analytics project using 10,000 reproducible synthetic retail transactions from 2024–2025. All amounts are INR. This is a demonstration, not actual company data.

## Business objectives
Understand revenue, gross profit, regional performance, product mix and repeat purchasing. Each row represents a single-product order. Profit excludes operating expenses and taxes.

## Quick start (Python 3.11 recommended)
```bash
python -m venv .venv
```
Windows PowerShell: `.venv\Scripts\Activate.ps1` (or use `.venv\Scripts\python.exe` directly).
macOS/Linux: `source .venv/bin/activate`.
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open http://localhost:8501. The included CSV means no database setup is required for the dashboard.

## SQL and testing
```bash
python build_database.py
python -m pip install pytest
python -m pytest -q
```
Open `data/retail.db` in a SQLite client and execute `queries.sql`. Regenerate the CSV with `python generate_data.py` if desired (fixed seed 42).

## Data dictionary
| Column | Meaning |
|---|---|
| order_id | Unique order identifier |
| customer_id | Synthetic customer identifier |
| date | Order date |
| region | Sales region |
| category, product | Product classification and name |
| quantity | Units sold |
| unit_price, unit_cost | INR per unit |
| discount | Fractional discount (0.10 = 10%) |
| revenue | Derived: quantity × price × (1 − discount) |
| profit | Derived: revenue − quantity × cost |

## Findings (full dataset)
- Revenue ₹66,654,084; gross profit ₹19,568,878.87; gross margin 29.36%.
- 10,000 orders from 2,181 distinct customers; average order ₹6,665.41.
- Electronics generates ₹35,799,280 (53.7% of revenue).
- South leads regional revenue at ₹14,025,051.
- Customer segments: one-time (1 order), repeat (2–4), loyal (5+), calculated within the selected period.

## Method and limitations
The pipeline parses dates, removes duplicate order IDs, excludes missing required fields and invalid quantities, prices, costs and discounts, then computes financial metrics. SQLite aggregates are reconciled against Pandas in automated tests. The synthetic data cannot establish real-world customer behaviour or business recommendations. No browser-level test was performed in the creation environment because Streamlit was unavailable there.

## GitHub and deployment
Extract the ZIP, create a GitHub repository named `retail-sales-analytics`, and upload the contents of this folder (including `.github`). Alternatively use GitHub Desktop: create a repository from the extracted folder, commit and publish. On Streamlit Community Cloud, choose the repository, branch and `app.py` as the entry point. No secrets are needed.

## Files
- `app.py`: dashboard and filters
- `analytics.py`: cleaning, metrics, segmentation and SQL
- `generate_data.py`: reproducible data generator
- `data/sales.csv`: input dataset
- `build_database.py`, `queries.sql`: SQLite analysis
- `tests/`: automated checks
- `.github/workflows/tests.yml`: CI workflow
