# DRD: Olist E-Commerce Pipeline
> Status: DRAFT — Pending Phase 2 sign-off

## Source Overview
| Attribute | Value |
|-----------|-------|
| Source | Olist Brazilian E-Commerce (Kaggle) |
| Format | CSV (9 files) |
| Frequency | Static dataset — daily batch simulation |
| Volume | ~100k orders, ~830k order items, ~100k customers |
| Ingestion pattern | Snapshot |

## Source Files & Schema

### olist_orders_dataset.csv (→ fact_orders)
| Column | Type | Nullable | Description |
|--------|------|----------|-------------|
| order_id | string | N | PK |
| customer_id | string | N | FK → customers |
| order_status | string | N | approved/delivered/shipped/etc |
| order_purchase_timestamp | timestamp | N | order placed time |
| order_approved_at | timestamp | Y | payment approved time |
| order_delivered_carrier_date | timestamp | Y | handed to carrier |
| order_delivered_customer_date | timestamp | Y | NULL if not delivered |
| order_estimated_delivery_date | timestamp | N | expected delivery |

### olist_order_items_dataset.csv (→ fact_order_items)
| Column | Type | Nullable | Description |
|--------|------|----------|-------------|
| order_id | string | N | FK → orders |
| order_item_id | int | N | sequence within order |
| product_id | string | N | FK → products |
| seller_id | string | N | FK → sellers |
| shipping_limit_date | timestamp | N | seller must ship by |
| price | float | N | item price |
| freight_value | float | N | shipping cost |

### olist_order_payments_dataset.csv (→ fact_payments)
| Column | Type | Nullable | Description |
|--------|------|----------|-------------|
| order_id | string | N | FK → orders |
| payment_sequential | int | N | installment sequence |
| payment_type | string | N | credit_card/boleto/etc |
| payment_installments | int | N | total installments |
| payment_value | float | N | value per installment |

### olist_customers_dataset.csv (→ dim_customers)
| Column | Type | Nullable | Description |
|--------|------|----------|-------------|
| customer_id | string | N | PK (per order) |
| customer_unique_id | string | N | true customer identifier |
| customer_zip_code_prefix | string | N | SCD2 tracking key |
| customer_city | string | N | |
| customer_state | string | N | |

### olist_sellers_dataset.csv (→ dim_sellers)
| Column | Type | Nullable | Description |
|--------|------|----------|-------------|
| seller_id | string | N | PK |
| seller_zip_code_prefix | string | N | SCD2 tracking key |
| seller_city | string | N | |
| seller_state | string | N | |

### olist_products_dataset.csv (→ dim_products)
| Column | Type | Nullable | Description |
|--------|------|----------|-------------|
| product_id | string | N | PK |
| product_category_name | string | Y | Portuguese — join translation |
| product_name_lenght | int | Y | |
| product_description_lenght | int | Y | |
| product_photos_qty | int | Y | |
| product_weight_g | int | Y | |
| product_length_cm | int | Y | |
| product_height_cm | int | Y | |
| product_width_cm | int | Y | |

## Known Data Issues
| Issue | Observed | Impact | Strategy |
|-------|----------|--------|----------|
| order_delivered_customer_date NULLs | ~3% rows | DSO calculation incomplete | NULL = in-progress, flag dq_delivered_flag, exclude dari DSO calc |
| payments: multiple rows per order | installment pattern | grain confusion | grain = per installment (order_id + payment_sequential) |
| geolocation: duplicate zip_code_prefix | multiple lat/lng per zip | dim join fanout | dedupe by keeping first occurrence |
| product_category_name NULLs | ~600 products | category reporting gap | join translation table, NULL → 'uncategorized' |
| customer_id vs customer_unique_id | customer_id per-order, unique_id per-person | SCD2 key selection | use customer_unique_id as SCD2 natural key |

## Sign-off Gate
| Agent | Status | Reason |
|-------|--------|--------|
| BA | PENDING | - |
| DA | PENDING | - |
| SDE | PENDING | - |
| DPE | PENDING | - |
| DQS | PENDING | - |
| PM | PENDING | - |

## Hard Blockers Before Phase 3
[ ] Grain defined untuk setiap fact table (DONE — locked dalam CLAUDE.md)
[ ] DA + DPE sync confirmed
[ ] Upstream issues flagged + strategy decided (DONE — 5 issues above)
[ ] Source pattern decided: Snapshot
[ ] DEBATE_LOG_phase_2.md generated
