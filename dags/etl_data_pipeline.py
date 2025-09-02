from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

from etl_tfm.scripts.extract import extract_all
from etl_tfm.scripts.transform import transform_all
from etl_tfm.scripts.load import load_all

default_args = {
    "start_date": datetime(2024, 1, 1),
}

with DAG(
    dag_id="etl_data_pipeline",
    schedule_interval="@daily",
    default_args=default_args,
    catchup=False,
    tags=["etl", "weather", "exchange", "crypto"],
) as dag:

    extract_task = PythonOperator(
        task_id="extract_all",
        python_callable=extract_all,
    )

    transform_task = PythonOperator(
        task_id="transform_all",
        python_callable=transform_all,
    )

    load_task = PythonOperator(
        task_id="load_all",
        python_callable=load_all,
    )

    extract_task >> transform_task >> load_task
