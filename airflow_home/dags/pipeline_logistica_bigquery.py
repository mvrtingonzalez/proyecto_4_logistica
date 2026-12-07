
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime, timedelta
from pathlib import Path
import logging


# =====================================================
# 1. CONFIGURACIÓN GENERAL
# =====================================================

PROJECT_DIR = Path(__file__).resolve().parents[2]


def notificar_error(context):
    task_instance = context["task_instance"]

    logging.error("ALERTA: Una tarea del pipeline BigQuery ha fallado")
    logging.error(f"Tarea: {task_instance.task_id}")
    logging.error(f"DAG: {task_instance.dag_id}")
    logging.error(f"Fecha de ejecución: {context['logical_date']}")


# =====================================================
# 2. DEFINICIÓN DEL DAG
# =====================================================

with DAG(
    dag_id="pipeline_logistica_bigquery",
    description="Pipeline de procesamiento y análisis logístico con BigQuery",
    start_date=datetime(2026, 12, 6),
    schedule=None,
    catchup=False,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=1),
        "on_failure_callback": notificar_error,
    },
) as dag:

    # -------------------------------------------------
    # TAREA 1: TRANSFORMAR DATOS
    # -------------------------------------------------

    transformar_datos = BashOperator(
        task_id="transformar_datos",
        bash_command=f"{PROJECT_DIR}/.venv/bin/python scripts/transformaciones.py",
        cwd=str(PROJECT_DIR),
    )

    # -------------------------------------------------
    # TAREA 2: VALIDAR CALIDAD
    # -------------------------------------------------

    validar_calidad = BashOperator(
        task_id="validar_calidad",
        bash_command=f"{PROJECT_DIR}/.venv/bin/python scripts/validar_calidad.py",
        cwd=str(PROJECT_DIR),
    )

    # -------------------------------------------------
    # TAREA 3: CARGAR DATOS A BIGQUERY
    # -------------------------------------------------

    cargar_bigquery = BashOperator(
        task_id="cargar_bigquery",
        bash_command=f"{PROJECT_DIR}/.venv-airflow/bin/python scripts/cargar_bigquery.py",
        cwd=str(PROJECT_DIR),
    )

    # -------------------------------------------------
    # TAREA 4: EJECUTAR DBT BIGQUERY
    # -------------------------------------------------

    ejecutar_dbt_bigquery = BashOperator(
        task_id="ejecutar_dbt_bigquery",
        bash_command=(
            f"{PROJECT_DIR}/.venv-bigquery/bin/dbt build "
            "--project-dir dbt_logistica_bigquery "
            "--profiles-dir ~/.dbt "
            "--profile logistica"
        ),
        cwd=str(PROJECT_DIR),
    )

    # -------------------------------------------------
    # DEPENDENCIAS
    # -------------------------------------------------

    transformar_datos >> validar_calidad >> cargar_bigquery >> ejecutar_dbt_bigquery
