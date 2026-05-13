"""
olist_pipeline_dag.py — Olist E-Commerce Pipeline
Modelling    : Kimball — Star Schema
Facts        : fact_orders, fact_order_items, fact_payments
Dimensions   : dim_customers (SCD2), dim_sellers (SCD2), dim_products (SCD1), dim_date
Schedule     : @daily (trigger manually untuk demo)
Alerting     : Slack webhook on success + failure
"""

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.providers.slack.operators.slack_webhook import SlackWebhookOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'raja-luqman',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

def slack_success(context):
    SlackWebhookOperator(
        task_id='slack_success',
        slack_webhook_conn_id='slack_webhook',
        message=f"✅ *olist-pipeline* — Success | {context['ds']} | All tasks green",
    ).execute(context)

def slack_failure(context):
    SlackWebhookOperator(
        task_id='slack_failure',
        slack_webhook_conn_id='slack_webhook',
        message=f"❌ *olist-pipeline* — FAILED: {context['task_instance'].task_id} | {context['ds']}",
    ).execute(context)

with DAG(
    dag_id='olist_ecommerce_pipeline',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False,
    on_success_callback=slack_success,
    on_failure_callback=slack_failure,
    tags=['ecommerce', 'kimball', 'olist', 'portfolio'],
) as dag:

    bronze = PythonOperator(
        task_id='bronze_ingest',
        python_callable=lambda: __import__('bronze.bronze_pipeline', fromlist=['']).run(),
    )

    silver = PythonOperator(
        task_id='silver_transform',
        python_callable=lambda: __import__('silver.silver_pipeline', fromlist=['']).run(),
    )

    silver_dq = PythonOperator(
        task_id='silver_dq_check',
        python_callable=lambda: __import__('data_quality.run_silver_suite', fromlist=['']).run(),
    )

    gold_run = BashOperator(
        task_id='gold_dbt_run',
        bash_command='cd gold && dbt run --profiles-dir . --project-dir .',
    )

    gold_test = BashOperator(
        task_id='gold_dbt_test',
        bash_command='cd gold && dbt test --profiles-dir . --project-dir .',
    )

    bronze >> silver >> silver_dq >> gold_run >> gold_test
