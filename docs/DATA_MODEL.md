# Data Model: Olist E-Commerce Pipeline
> Owner: Data Architect | Status: DRAFT — Pending Phase 3 sign-off
> Co-validated by: Data Platform Engineer (feasibility)

## Paradigm Decision
Chosen  : Kimball — Star Schema
Reason  : Aggregate-heavy analytics (DSO, fulfillment rate, GMV), 3 fact tables,
          manageable join complexity, 100k rows sesuai untuk Codespace + Databricks CE
Tradeoff: Less storage, more compute (joins needed at query time).
          Sesuai untuk free tier — ADLS storage Azure murah, compute Databricks CE 15GB fit.

## Why Not OBT
OBT rejected — complex Array/Struct types = memory risk kat Databricks CE 15GB.
100k orders tak justify OBT storage duplication. Kimball standard untuk analytics use case ni.

## Fact Tables
### fact_orders
- Grain   : 1 row = 1 order
- Source  : olist_orders_dataset.csv
- Pattern : Snapshot
- Key cols: order_id (PK), customer_id (FK)
- Partition: order_purchase_date

### fact_order_items
- Grain   : 1 row = 1 line item dalam 1 order
- Source  : olist_order_items_dataset.csv
- Pattern : Snapshot
- Key cols: order_id + order_item_id (composite PK), seller_id, product_id (FKs)
- Partition: order_purchase_date (dari fact_orders join)

### fact_payments
- Grain   : 1 row = 1 payment installment
- Source  : olist_order_payments_dataset.csv
- Pattern : Snapshot
- Key cols: order_id + payment_sequential (composite PK)
- Note    : SUM(payment_value) per order_id = total order value

## Dimension Tables
### dim_customers
- SCD Type: 2
- Reason  : customer_zip_code_prefix boleh berubah — nak track historical location
- Natural key: customer_unique_id
- Surrogate key: customer_key (hash)
- SCD cols: valid_from, valid_to, is_current

### dim_sellers
- SCD Type: 2
- Reason  : seller city/state boleh berubah — nak track seller location history
- Natural key: seller_id
- Surrogate key: seller_key (hash)
- SCD cols: valid_from, valid_to, is_current

### dim_products
- SCD Type: 1
- Reason  : product catalog — history tak penting, overwrite okay
- Natural key: product_id
- Note    : join product_category_name_translation untuk English name

### dim_date
- SCD Type: Static/None
- Source  : Generated (date spine 2016-2018)
- Cols    : date_id, year, quarter, month, week, day_of_week, is_weekend

## SCD Type 2 Implementation
start_date, end_date, is_current
Backfill supported via Delta Lake time travel
Dedup logic: MERGE INTO dim_customers USING staging ON natural_key

## Physical Layer (validated by DPE)
[x] Databricks CE 15GB — fit (100k orders, Kimball joins manageable)
[x] ADLS Gen2 storage — cost sustainable (<$10 untuk dataset size ni)
[x] Delta Lake MERGE — supported untuk SCD Type 2
[x] Snowflake credit — Gold queries only, sustainable

## Sign-off Gate
| Agent | Status | Reason |
|-------|--------|--------|
| DA | PENDING | - |
| DPE | PENDING | - |
| SDE | PENDING | - |
| AE | PENDING | - |
| PM | PENDING | - |

## Hard Blockers Before Phase 4
[ ] Grain locked — explicit, agreed (DONE)
[ ] SCD type per dimension confirmed (DONE)
[ ] Storage vs compute tradeoff documented (DONE)
[ ] DA + DPE feasibility sync confirmed
[ ] Paradigm ADR written
[ ] DEBATE_LOG_phase_3.md generated
