# DQD: Olist E-Commerce Pipeline
> Status: DRAFT — Pending Phase 5 sign-off

## Bronze Suite
| Check | Rule | Severity | Action |
|-------|------|----------|--------|
| Row count | Source count = Bronze count | CRITICAL | Block + alert |
| ingestion_ts | NOT NULL | CRITICAL | Reject |
| order_id format | 32-char hex string | HIGH | Quarantine |
| All 9 files ingested | File count = 9 | CRITICAL | Block |

## Silver Suite
| Column | Rule | Severity | Action |
|--------|------|----------|--------|
| order_id | NOT NULL, UNIQUE in orders | CRITICAL | Reject + alert |
| (order_id, order_item_id) | UNIQUE in order_items | HIGH | Keep latest |
| (order_id, payment_sequential) | UNIQUE in payments | HIGH | Keep latest |
| customer_unique_id | NOT NULL | CRITICAL | Reject |
| is_current per customer | Only one True per customer_unique_id | CRITICAL | Alert DQS |
| price, freight_value | >= 0 | HIGH | Quarantine negative |

## Gold Suite (dbt tests)
| Check | Rule | Severity |
|-------|------|----------|
| fact_orders.customer_key | FK in dim_customers | CRITICAL |
| fact_order_items.seller_key | FK in dim_sellers | CRITICAL |
| fact_order_items.product_key | FK in dim_products | CRITICAL |
| fact_payments.order_id | FK in fact_orders | CRITICAL |
| dbt tests | All not_null, unique, relationships pass | CRITICAL |

## Action on Failure
CRITICAL : Block downstream + Slack alert dalam 15 minit
HIGH     : Quarantine bad rows, continue clean rows
MEDIUM   : dq_flag=True + log warning + continue
