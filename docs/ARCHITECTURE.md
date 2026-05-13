# Architecture: Olist E-Commerce Pipeline
> Status: DRAFT — Pending Phase 3 sign-off

## Stack
| Layer | Tool | Constraint |
|-------|------|------------|
| Storage | Azure ADLS Gen2 | $200 credit, 30 hari |
| Bronze | Delta Lake | ACID, time travel |
| Silver | PySpark + Databricks CE | 15GB RAM |
| Gold | dbt Core + Snowflake | $400 credit |
| Orchestration | Airflow standalone | localhost:8080 |
| Quality | Great Expectations | Suite per layer |
| BI | Power BI | Gold consumer |

## Data Flow
Kaggle CSV (9 files)
  → ADLS landing/ (staging/prod) atau data/ (dev)
  → Bronze Delta Lake (raw + metadata)
  → Silver PySpark (clean, dedupe, SCD2)
  → Gold dbt/Snowflake (Star Schema, KPIs)
  → Power BI (dashboards)

## Data Modelling
Paradigm : Kimball — Star Schema
Facts    : fact_orders, fact_order_items, fact_payments
Dims     : dim_customers (SCD2), dim_sellers (SCD2), dim_products (SCD1), dim_date (static)
Grain    : See docs/DATA_MODEL.md

## Environments
dev     → 1000 rows, local PySpark, manual trigger
staging → full 100k orders, Airflow scheduled, GX validation
prod    → cloud promote (ADF/Databricks), screenshot evidence
