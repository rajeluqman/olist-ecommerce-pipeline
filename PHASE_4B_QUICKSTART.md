# Phase 4B Quick Start — Gold Layer Setup

## ✅ What's Ready

1. **dbt project configured**
   - [profiles.yml](gold/dbt_models/profiles.yml) created with Snowflake connection
   - Connection tested: ✅ Snowflake ke65194.ap-southeast-5.aws
   - 15 dbt models ready (6 staging + 2 intermediate + 7 marts)

2. **Databricks export script ready**
   - [03_export_silver_to_parquet.py](databricks_notebooks/03_export_silver_to_parquet.py)
   - Converts Silver Delta → Parquet for Snowflake

3. **Snowflake setup script ready**
   - [snowflake_setup.sql](scripts/snowflake_setup.sql)
   - Creates external stage + external tables

4. **Automation scripts**
   - [run_dbt.sh](scripts/run_dbt.sh) — one-command dbt execution
   - [PHASE_4B_EXECUTION_GUIDE.md](scripts/PHASE_4B_EXECUTION_GUIDE.md) — detailed walkthrough

---

## 🚀 Execution Sequence (3 Steps)

### Step 1: Export Silver to Parquet (Databricks)

**Run in Databricks:**
1. Open workspace: https://adb-7405607208964681.1.azuredatabricks.net/
2. Import notebook: `databricks_notebooks/03_export_silver_to_parquet.py`
3. Run all cells (takes ~2-3 minutes)
4. Verify output: 6 tables exported → `silver_parquet/` in ADLS Gen2

**Expected result:**
```
✅ Success: 6/6 tables
📊 Total rows exported: ~250,000
Parquet path: azure://azolistpiepeline.blob.core.windows.net/olist-staging/silver_parquet/
```

---

### Step 2: Setup Snowflake External Stage

**Run in Snowflake UI:**
1. Login: https://app.snowflake.com/ (ke65194.ap-southeast-5.aws)
2. Open SQL worksheet
3. Copy **ALL** SQL from `scripts/snowflake_setup.sql`
4. **CRITICAL:** Replace `<AZURE_TENANT_ID>` with your actual tenant ID
   - Get from: Azure Portal → Azure AD → Overview → Tenant ID
5. Run SQL sections 1-6

**Key step — Grant Azure permissions:**
```sql
DESC INTEGRATION azure_olist_integration;
-- Copy AZURE_CONSENT_URL
-- Open in browser → Grant "Storage Blob Data Reader"
-- Wait 2-5 minutes
```

**Verify:**
```sql
LIST @silver_stage;  -- Should show Parquet files
SELECT COUNT(*) FROM silver_external.orders;  -- Should return ~99k rows
```

---

### Step 3: Run dbt (Gold Marts)

**From Codespace terminal:**
```bash
# Quick method (recommended)
./scripts/run_dbt.sh

# Manual method
cd gold/dbt_models
export $(grep -v '^#' ../../.env.staging | xargs)
dbt deps --profiles-dir .
dbt run --target staging --profiles-dir .
dbt test --target staging --profiles-dir .
```

**Expected output:**
```
✅ 15 models executed (6 staging + 2 intermediate + 7 marts)
✅ 28 tests passed
✅ Marts created in Snowflake: olist_ecommerce.marts.*
```

**Verify in Snowflake:**
```sql
SHOW TABLES IN SCHEMA olist_ecommerce.marts;

SELECT 'fact_orders', COUNT(*) FROM marts.fact_orders
UNION ALL SELECT 'fact_order_items', COUNT(*) FROM marts.fact_order_items
UNION ALL SELECT 'fact_payments', COUNT(*) FROM marts.fact_payments;
```

---

## 📋 Checklist

Before starting:
- [ ] Bronze/Silver complete in Databricks (✅ from previous session)
- [ ] Snowflake credentials in `.env.staging` (✅ verified)
- [ ] dbt-snowflake installed (✅ version 1.7.0)
- [ ] dbt connection tested (✅ ke65194.ap-southeast-5.aws)

Step 1 - Databricks Export:
- [ ] Notebook run complete
- [ ] 6 Parquet folders created in `silver_parquet/`
- [ ] Row counts match Silver Delta (~250k total)

Step 2 - Snowflake Setup:
- [ ] Database `olist_ecommerce` created
- [ ] Storage integration created + Azure consent granted
- [ ] External stage `silver_stage` accessible
- [ ] 6 external tables created in `silver_external` schema
- [ ] External table row counts verified

Step 3 - dbt Execution:
- [ ] dbt deps installed (dbt-utils)
- [ ] dbt run success (15/15 models)
- [ ] dbt test passed (28/28 tests)
- [ ] Marts visible in Snowflake

Validation:
- [ ] Fact-dimension joins work
- [ ] Sample KPI query executed (DSO, fulfillment rate)
- [ ] Row counts match expectations

---

## 🔧 Troubleshooting

**Issue: "LIST @silver_stage" returns empty**
- Solution: Check Azure consent URL → Grant permissions → Wait 5 min

**Issue: dbt run fails "source not found"**
- Solution: Verify `SHOW EXTERNAL TABLES IN SCHEMA silver_external;` returns 6 tables

**Issue: External table returns 0 rows**
- Solution: Check Parquet path in external table definition → Should be `@silver_stage/<table_name>/`

**Issue: Snowflake warehouse suspended**
- Solution: Snowflake UI → Warehouses → COMPUTE_WH → Resume

---

## 📊 Expected Timeline

- Step 1 (Databricks export): 2-3 minutes
- Step 2 (Snowflake setup): 10-15 minutes (including Azure consent wait)
- Step 3 (dbt run): 2-5 minutes
- **Total: 15-25 minutes**

---

## 📝 Cost Tracking

Track in COST_LOG.md:
- Databricks Serverless: ~$0.50 (export job)
- Snowflake credits: ~2-3 credits (setup + dbt run) from $400 trial
- ADLS Gen2 storage: <1GB (free tier)

---

## 🎯 Success Criteria (Phase 4b Sign-off)

- [x] Bronze Layer: 9 Delta tables ✅
- [x] Silver Layer: 7 tables (SCD Type 2) ✅
- [ ] Gold Layer: 7 marts (Kimball Star Schema) ← **Current step**
- [ ] dbt tests passed
- [ ] KPI queries validated
- [ ] Cost documented
- [ ] Screenshots captured

---

## Next After Phase 4b

Phase 5: DQD + OPS
- Great Expectations validation
- Airflow orchestration (local)
- Monitoring + Slack alerts
- Production runbook

---

**Current Status:** Ready to execute Step 1 (Databricks export)
**Next Command:** Open Databricks → Import `databricks_notebooks/03_export_silver_to_parquet.py` → Run all

**Detailed guide:** [scripts/PHASE_4B_EXECUTION_GUIDE.md](scripts/PHASE_4B_EXECUTION_GUIDE.md)
