# Resume Guide — Phase 4b Gold Layer

## Current Status (2026-05-14)

✅ **COMPLETED:**
- Azure Databricks workspace (Serverless + Unity Catalog)
- Dataset: 9 CSVs (126MB) uploaded to ADLS Gen2 staging
- **Bronze Layer:** 9 Delta tables ingested ✅
- **Silver Layer:** 7 tables (3 facts + 4 dimensions) transformed with SCD Type 2 ✅

⏳ **REMAINING:**
- Snowflake external stage configuration
- dbt Core run (Gold marts)
- Great Expectations validation
- E2E testing + benchmarks
- Cost documentation + Phase 4b sign-off

---

## Next Steps (Start New Session)

### 1. Snowflake External Stage Setup

**Goal:** Configure Snowflake to read Silver Delta tables dari ADLS Gen2.

**Steps:**
```sql
-- In Snowflake worksheet
USE DATABASE olist_ecommerce;
USE SCHEMA STAGING;

-- Create storage integration (Azure ADLS Gen2)
CREATE OR REPLACE STORAGE INTEGRATION azure_olist_integration
  TYPE = EXTERNAL_STAGE
  STORAGE_PROVIDER = AZURE
  ENABLED = TRUE
  AZURE_TENANT_ID = '<tenant-id>'
  STORAGE_ALLOWED_LOCATIONS = ('azure://azolistpiepeline.blob.core.windows.net/olist-staging/silver/');

-- Grant integration to role
GRANT USAGE ON INTEGRATION azure_olist_integration TO ROLE SYSADMIN;

-- Create external stage
CREATE OR REPLACE STAGE olist_silver_stage
  URL = 'azure://azolistpiepeline.blob.core.windows.net/olist-staging/silver/'
  STORAGE_INTEGRATION = azure_olist_integration
  FILE_FORMAT = (TYPE = PARQUET);

-- Test access
LIST @olist_silver_stage;
```

### 2. dbt Core Execution

**Location:** `gold/dbt_models/`

**Run:**
```bash
cd gold/dbt_models
dbt run --target staging --profiles-dir .
dbt test --target staging
```

**Expected Output:**
- 15 models executed (6 staging + 2 intermediate + 7 marts)
- 28 tests passed
- Gold layer tables created in Snowflake STAGING schema

### 3. Validation & Testing

- Run Great Expectations: `pytest tests/test_end_to_end.py`
- Capture benchmarks (execution time, row counts, costs)
- Screenshot evidence (Databricks tables, Snowflake marts)

### 4. Documentation & Sign-off

- Update COST_LOG.md (Azure Databricks + Snowflake usage)
- Finalize DEBATE_LOG_phase_4b.md
- Update PROJECT_STATUS.md → Phase 4b ✅ COMPLETE
- Create sign-off entry in sign-offs/SIGN_OFF_LOG.md

---

## Key Credentials (Reference)

**Azure ADLS Gen2:**
- Account: azolistpiepeline
- Container: olist-staging
- Paths:
  - Bronze: `abfss://olist-staging@azolistpiepeline.dfs.core.windows.net/bronze/`
  - Silver: `abfss://olist-staging@azolistpiepeline.dfs.core.windows.net/silver/`

**Databricks:**
- Workspace: https://adb-7405607208964681.1.azuredatabricks.net/ ✅
- Unity Catalog: olist_storage_credential → olist_staging_landing

**Snowflake:**
- Account: ke65194.ap-southeast-5.aws
- Database: olist_ecommerce
- Schema: STAGING (for Phase 4b)

---

## Prompt for New Session

"Continue Phase 4b dari Snowflake external stage setup. Bronze/Silver dah complete on Databricks. Need setup Snowflake → run dbt → validation."

