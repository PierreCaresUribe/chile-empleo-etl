from datetime import datetime
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

REPO_DIR = "/home/pierrec/chile-empleo-etl"
VENV_BIN = f"{REPO_DIR}/.venv/bin"
DBT_DIR = f"{REPO_DIR}/transformacion_btm"

with DAG(
    dag_id="pipeline_pagos_btm",
    description="Orquestación end-to-end: ETL Python -> dbt run -> dbt test",
    start_date=datetime(2026, 1, 1),
    schedule="@monthly",
    catchup=False,
    tags=["portafolio", "btm", "dbt", "postgres"],
) as dag:

    extraer_cargar_raw = BashOperator(
        task_id="extraer_cargar_raw",
        bash_command=f"cd {REPO_DIR} && {VENV_BIN}/python etl.py",
    )

    transformar_dbt = BashOperator(
        task_id="transformar_dbt",
        bash_command=f"cd {DBT_DIR} && {VENV_BIN}/dbt run",
    )

    validar_calidad_dbt = BashOperator(
        task_id="validar_calidad_dbt",
        bash_command=f"cd {DBT_DIR} && {VENV_BIN}/dbt test",
    )

    extraer_cargar_raw >> transformar_dbt >> validar_calidad_dbt
