# Olist E-Commerce Pipeline

End-to-end Medallion Architecture pipeline — Olist Brazilian E-Commerce dataset (100k+ orders).
Backs two resume projects: E-Commerce DE pipeline (Bronze/Silver) + Order-to-Cash AE layer (Gold).

## Data Model
- Paradigm : Kimball — Star Schema
- Facts    : fact_orders (1 order), fact_order_items (1 line item), fact_payments (1 installment)
- Dims     : dim_customers (SCD2), dim_sellers (SCD2), dim_products (SCD1), dim_date (static)

## Tech Stack
| Layer | Tool |
|-------|------|
| Storage | Azure ADLS Gen2 + Delta Lake |
| Silver | PySpark + Databricks CE |
| Gold | dbt Core + Snowflake |
| Orchestration | Apache Airflow standalone |
| Quality | Great Expectations |
| BI | Power BI |

## Architecture
```
Kaggle (9 CSVs)
  → ADLS Gen2 landing/
  → Bronze Delta Lake (raw + metadata)
  → Silver PySpark/Databricks (clean, dedupe, SCD Type 2)
  → Gold dbt/Snowflake (Star Schema, KPIs)
  → Power BI
```

## KPIs
- DSO (Days Sales Outstanding)
- Order Fulfillment Rate
- On-Time Delivery Rate
- Seller GMV
- Revenue Recognition per Seller
- Customer Retention Rate
- Average Order Value

## Quick Start
```bash
cp .env.example .env.dev
# Fill credentials — see infrastructure/credentials/SETUP_GUIDE.txt
python bronze/download_dataset.py --env dev
# Claude Code: "Baca CLAUDE.md dan PROJECT_STATUS.md. Start Phase 1 — BRD."
```

## Progress
| Phase | Document | Status |
|-------|----------|--------|
| 0 | Setup + Scaffold | ✅ |
| 1 | BRD | ⏳ |
| 2 | DRD + Data Model | ⏳ |
| 3 | Architecture + SPEC | ⏳ |
| 4 | CODE + Evidence | ⏳ |
| 5 | DQD + OPS | ⏳ |

## Pipeline Evidence
### Airflow DAG
![airflow](docs/screenshots/airflow_dag_success.png)

### GX Validation Report
![gx](docs/screenshots/gx_validation_report.png)

### Snowflake Gold Layer
![snowflake](docs/screenshots/snowflake_gold_table.png)

### Slack Alert
![slack](docs/screenshots/slack_alert_success.png)
