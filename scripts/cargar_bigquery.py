
from google.cloud import bigquery
from pathlib import Path

# =====================================================
# 1. CONFIGURACIÓN DE BIGQUERY
# =====================================================

PROJECT_ID = "logistica-data-engineering"
DATASET_ID = "logistica_dw"
TABLE_ID = "shipping_events"

# Ruta del archivo Parquet procesado
RUTA_PARQUET = Path("data/processed/shipping_events_clean.parquet")

# Tabla de destino
TABLA_DESTINO = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"


# =====================================================
# 2. CARGA DE DATOS A BIGQUERY
# =====================================================

def cargar_datos():

    cliente = bigquery.Client(project=PROJECT_ID)

    try:
        # Verificar que el archivo exista
        if not RUTA_PARQUET.exists():
            raise FileNotFoundError(
                f"No se encontró el archivo: {RUTA_PARQUET}"
            )

        print("Archivo Parquet encontrado.")
        print(f"Destino: {TABLA_DESTINO}")

        # Configurar el trabajo de carga
        configuracion = bigquery.LoadJobConfig(
            source_format=bigquery.SourceFormat.PARQUET,
            write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE
        )

        # Cargar el archivo Parquet
        with RUTA_PARQUET.open("rb") as archivo:
            trabajo = cliente.load_table_from_file(
                archivo,
                TABLA_DESTINO,
                job_config=configuracion,
                location="US"
            )

        print(f"Trabajo de carga iniciado: {trabajo.job_id}")

        # Esperar a que termine la carga
        trabajo.result()

        # Consultar cantidad de registros cargados
        tabla = cliente.get_table(TABLA_DESTINO)

        print("\nCarga completada correctamente.")
        print(f"Registros cargados: {tabla.num_rows}")
        print(f"Tabla destino: {tabla.full_table_id}")

    except Exception as error:
        print("\nError durante la carga a BigQuery:", error)
        raise

    finally:
        cliente.close()
        print("Conexión con BigQuery cerrada.")


# =====================================================
# 3. EJECUCIÓN PRINCIPAL
# =====================================================

if __name__ == "__main__":
    cargar_datos()

