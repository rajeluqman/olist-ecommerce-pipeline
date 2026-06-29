# Decision Log — Olist E-Commerce Pipeline

| Date | Decision | Owner | Doc |
|---|---|---|---|
| Phase 0 | Kimball star schema over OBT (3 facts + 4 dims) | Data Architect | `docs/ADR/ADR-001-data-modelling-paradigm.md` |
| Phase 0 | Per-dimension SCD strategy: SCD2 for `dim_customers`/`dim_sellers`, SCD1 for `dim_products` | Data Architect | `docs/ADR/ADR-001-data-modelling-paradigm.md` (grain), made explicit/binding in `docs/ADR/ADR-002-scd-strategy.md` (this retrofit) |
| 2026-06-28 | Backfill Slack failure alerting (`apache-airflow-providers-slack` was a declared, unused dependency) — pattern ported from `creative_intelligence_lab`'s `_notify_slack_failure`, failure-only channel, graceful no-op if `SLACK_WEBHOOK_URL` unset | Data Platform Engineer | `docs/ADR/ADR-003-slack-alerting.md`, `airflow/dags/olist_pipeline_dag.py` |
| 2026-06-28 | Fixed 2 pre-existing doc-path typos (`gold/models/` → `gold/dbt_models/`; `tests/great_expectations/...` → `data_quality/great_expectations/expectations/...`) found while building `tests/doc_reference_contract.py` — reality over doc wording | Documentation Sherpa | `docs/ARCHITECTURE.md`, `docs/PIPELINE_SPEC.md`, flagged in `PROJECT_STATUS.md` "Doc gaps found" |
| 2026-06-28 | Resume "Azure Data Factory (ADF)" claim is unsupported by the repo (ingestion is Kaggle API + Databricks COPY INTO) — flagged for owner to correct the resume wording, not fabricated in code | Business Analyst | `INTERVIEW_GUIDE.md` |
| 2026-06-28 | Governance retrofit (CLAUDE.md, 9-agent roster, hook, 3 contracts, repo-map, Confluence sync, learning + simulation layer) ported from `creative_intelligence_lab` via the home-credit-pipeline template (not a literal copy — stacks differ) | Owner (approved pipeline-retrofit plan) | CIL's `architecture/pipeline_retrofit/01_OPUS_DECISIONS.md` (in the CIL repo, not this one) |
