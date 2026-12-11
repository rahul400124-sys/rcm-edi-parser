from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def parse_837_task():
    print("Step 1: Parse 837 Claim file")

def parse_835_task():
    print("Step 2: Parse 835 Remittance + DQ checks")

def fhir_task():
    print("Step 3: Convert to FHIR JSON")

def collection_rate_task():
    print("Step 4: Calculate Collection Rate = Paid / Billed")

with DAG(
    dag_id="rcm_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    t1 = PythonOperator(task_id="parse_837", python_callable=parse_837_task)
    t2 = PythonOperator(task_id="parse_835", python_callable=parse_835_task)
    t3 = PythonOperator(task_id="to_fhir", python_callable=fhir_task)
    t4 = PythonOperator(task_id="collection_rate", python_callable=collection_rate_task)

    t1 >> t2 >> t3 >> t4
