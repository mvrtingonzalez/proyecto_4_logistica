
import pandas as pd
import psycopg
import os

# Conexión con PostgreSQL
conexion = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="logistica_db",
    user="logistica_user",
    password=os.environ["DB_PASSWORD"]
)

try:
    # Leer archivo Parquet
    df = pd.read_parquet(
        "data/processed/shipping_events_clean.parquet"
    )

    print("Dimensiones del DataFrame:", df.shape)

    # Preparar valores nulos para PostgreSQL
    df = df.astype(object).where(pd.notna(df), None)

    # Obtener nombres de columnas
    columnas = df.columns.tolist()

    # Preparar consulta SQL
    consulta = f"""
        INSERT INTO shipping_events ({', '.join(columnas)})
        VALUES ({', '.join(['%s'] * len(columnas))})
	ON CONFLICT (order_id) DO NOTHING
    """

    # Convertir DataFrame en registros
    registros = list(df.itertuples(index=False, name=None))

    # Insertar registros por lotes
    tamano_lote = 1000

    with conexion.cursor() as cursor:
        for inicio in range(0, len(registros), tamano_lote):
            lote = registros[inicio:inicio + tamano_lote]

            cursor.executemany(consulta, lote)

            print(
                f"Registros procesados: "
                f"{min(inicio + tamano_lote, len(registros))}"
                f"/{len(registros)}"
            )

    # Confirmar transacción
    conexion.commit()

    print("\nCarga completada correctamente.")

except Exception as error:
    conexion.rollback()
    print("\nError durante la carga:", error)
    raise

finally:
    conexion.close()
    print("Conexión cerrada.")
