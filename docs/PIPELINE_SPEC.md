# Pipeline SPEC: Olist E-Commerce Pipeline
> Status: DRAFT — Pending Phase 3 sign-off

## Bronze Layer
Input  : ADLS landing/ (9 Olist CSVs) atau data/ (dev local)
Output : Delta Lake bronze.[table_name]
Logic  : Store as-is + ingestion_ts, source_system='olist_kaggle', batch_id

Tables:
  bronze.raw_orders, bronze.raw_order_items, bronze.raw_payments
  bronze.raw_customers, bronze.raw_sellers, bronze.raw_products
  bronze.raw_reviews, bronze.raw_geolocation, bronze.raw_category_translation

## Silver Layer
Steps per fact/dim:

### silver.orders (→ fact_orders)
1. TYPE CAST   : timestamps STRING → TIMESTAMP
2. NULL HANDLE : order_delivered_customer_date NULL → allowed (in-progress)
                 order_approved_at NULL → dq_approved_flag = False
3. DERIVE      : is_delivered = (order_status = 'delivered' AND delivered_date IS NOT NULL)
                 is_on_time = (delivered_date <= estimated_date) WHERE delivered
4. DEDUPLICATE : Keep latest ingestion_ts per order_id

### silver.order_items (→ fact_order_items)
1. TYPE CAST   : price, freight_value → FLOAT
2. DERIVE      : gmv = price + freight_value
3. DEDUPLICATE : Keep latest per (order_id, order_item_id)

### silver.payments (→ fact_payments)
1. TYPE CAST   : payment_value → FLOAT
2. VALIDATE    : SUM(payment_value) per order_id should match expected
3. DEDUPLICATE : Keep latest per (order_id, payment_sequential)

### silver.customers (→ dim_customers SCD2)
1. DEDUPLICATE : Keep latest per customer_unique_id
2. SCD TYPE 2  : MERGE on customer_unique_id
                 INSERT new record if zip_code_prefix changed
                 UPDATE old record: valid_to = today, is_current = False

### silver.sellers (→ dim_sellers SCD2)
1. SCD TYPE 2  : MERGE on seller_id
                 INSERT new record if city/state changed
                 UPDATE old record: valid_to = today, is_current = False

### silver.products (→ dim_products SCD1)
1. JOIN        : product_category_name_translation for English name
2. NULL HANDLE : category NULL → 'uncategorized'
3. OVERWRITE   : Full refresh (SCD Type 1)

### silver.geolocation
1. DEDUPLICATE : Keep first occurrence per zip_code_prefix

## Gold Layer (dbt)
Models : staging → intermediate → marts
See .claude/agents/06-analytics-engineer.md for full model list

## Error Handling
- NULL critical cols (order_id, customer_id) → quarantine + CRITICAL alert
- Duplicates → keep latest by ingestion_ts, log count
- FK violation → quarantine + HIGH alert to DQS
- Geolocation dedup → log count removed, continue
