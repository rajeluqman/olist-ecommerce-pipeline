# OPS Runbook: Olist E-Commerce Pipeline
> Status: DRAFT — Pending Phase 5 sign-off

## Monitoring
Airflow UI : localhost:8080
GX Report  : docs/screenshots/gx_report_[date].html
Slack      : #olist-pipeline-alerts

## Alert SLAs
CRITICAL : 15 minit | HIGH : 1 jam | MEDIUM : Hari bekerja

## Bronze Fail — File Missing
Check : ADLS landing/ — semua 9 files ada?
Fix 1 : Re-run download_dataset.py --env staging
Fix 2 : Check AZURE_STORAGE_ACCOUNT credentials dalam .env.staging
Rerun : Airflow UI → Clear bronze_ingest task → Trigger

## Bronze Fail — Schema Mismatch
Check : Compare schema dalam bronze vs docs/DRD.md
Fix   : Kaggle dataset mungkin updated — re-check column names
Action: Update DRD + Bronze schema, escalate ke DA

## Silver GX CRITICAL Fail
Check  : docs/screenshots/gx_report.html → which expectation failed?
Fix 1  : NULL dalam critical cols → check Bronze quarantine table
Fix 2  : Dedup fail → check source for new duplicates
Rerun  : Clear silver_transform task → Trigger

## Databricks Cluster Terminated
Fix     : Login CE → Restart cluster → load latest checkpoint
Prevent : Checkpoint setiap 30 minit dalam Silver script

## dbt Test Fail — FK Violation
Check : Which fact/dim? Check Silver quarantine table
Fix 1 : FK violation → source data ada orphan records → quarantine + alert DQS
Fix 2 : SCD2 is_current issue → check Silver SCD merge logic
Rerun : dbt run → dbt test

## Backfill Procedure
1. Identify affected date range
2. Delete Silver partition (order_purchase_date = affected dates)
3. Rerun Bronze → Silver → Gold dengan date param
4. Verify: row count Silver = Bronze untuk affected dates
5. Verify: dbt test pass

## Azure Credit Monitor
Check : Azure Portal → Cost Management
Alert : <$150 remaining → DPE review + optimize
Alert : <$100 remaining → escalate ke human — pause cloud runs
