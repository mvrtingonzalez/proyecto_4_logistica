from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime
from pathlib import Path
from datetime import timedelta
import logging

def notificar_error(context):
    task_instance = context["task_instance"]

    logging.error("ALERTA: Una tarea del pipeline ha fallado")
    logging.error(f"Tarea: {task_instance.task_id}")
    logging.error(f"DAG: {task_instance.dag_id}")
    logging.error(f"Fecha de ejecución: {context['logical_date']}")

PROJECT_DIR = Path(__file__).resolve().parents[2]

with DAG(
    dag_id="pipeline_logistica",
    description="Pipeline de procesamiento y análisis de datos logísticos",
    start_date=datetime(2026, 12, 6),
    schedule="@daily",
    catchup=False,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=1),
	"on_failure_callback": notificar_error,
    },
) as dag:

    transformar_datos = BashOperator(
        task_id="transformar_datos",
        bash_command=f"{PROJECT_DIR}/.venv/bin/python scripts/transformaciones.py",
        cwd=str(PROJECT_DIR),
    )

    validar_calidad = BashOperator(
        task_id="validar_calidad",
        bash_command=f"{PROJECT_DIR}/.venv/bin/python scripts/validar_calidad.py",
        cwd=str(PROJECT_DIR),
    )

    cargar_postgres = BashOperator(
        task_id="cargar_postgres",
        bash_command=f"{PROJECT_DIR}/.venv/bin/python scripts/cargar_postgres.py",
        cwd=str(PROJECT_DIR),
    )

    ejecutar_dbt = BashOperator(
        task_id="ejecutar_dbt",
        bash_command=f"{PROJECT_DIR}/.venv/bin/dbt build",
        cwd=str(PROJECT_DIR / "dbt_logistica"),
    )

    transformar_datos >> validar_calidad >> cargar_postgres >> ejecutar_dbt
