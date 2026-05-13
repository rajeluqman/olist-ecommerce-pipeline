# BRD: Olist E-Commerce Pipeline
> Status: DRAFT — Pending Phase 1 sign-off
> Domain: E-Commerce | Dataset: Olist Brazilian E-Commerce

## Stakeholders
| Stakeholder | Role | Data Need |
|-------------|------|-----------|
| Finance Team | Revenue reporting | DSO, Revenue Recognition per seller/month |
| Operations | Delivery performance | Fulfillment rate, on-time delivery rate |
| Seller Management | Seller health | GMV, review score, churn risk |
| Management | Executive dashboard | Overall GMV, customer retention, order trends |

## Business Requirements
1. Track Order-to-Cash cycle — dari order placed sampai payment received
2. Monitor seller performance — GMV, fulfillment rate, review score per seller
3. Analyse customer behaviour — retention, AOV, repeat purchase rate
4. Daily Gold layer available by 6AM untuk reporting consumers

## KPIs
| KPI | Formula | Target | Frequency |
|-----|---------|--------|-----------|
| DSO | AVG(payment_date - order_purchase_ts) | <30 days | Daily |
| Order Fulfillment Rate | delivered / placed * 100 | >95% | Daily |
| On-Time Delivery Rate | on_time / delivered * 100 | >90% | Daily |
| Seller GMV | SUM(price + freight_value) per seller | Trend | Monthly |
| Revenue Recognition | SUM(payment_value) per seller/month | Trend | Monthly |
| Customer Retention Rate | repeat_customers / total * 100 | >20% | Monthly |
| Avg Order Value | SUM(payment_value) / COUNT(orders) | Trend | Weekly |

## Business Definitions
- "Order" = record dalam olist_orders_dataset dengan unique order_id
- "Delivered" = order_status = 'delivered' AND order_delivered_customer_date IS NOT NULL
- "On-Time" = order_delivered_customer_date <= order_estimated_delivery_date
- "DSO" = payment approval date - order purchase timestamp
- "GMV" = price + freight_value (gross, sebelum deductions)
- "Repeat Customer" = customer_unique_id yang ada >1 order

## SLA
- Gold layer available by 6AM daily
- Pipeline failure alert dalam 15 minit via Slack

## Sign-off Gate
| Agent | Status | Reason | Date |
|-------|--------|--------|------|
| BA | PENDING | - | - |
| PO | PENDING | - | - |
| PM | PENDING | - | - |
| DQS | PENDING | - | - |
