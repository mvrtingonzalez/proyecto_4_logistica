
import pandas as pd

# =====================================================
# 1. CARGA Y COPIA DEL DATASET
# =====================================================

df = pd.read_csv("data/raw/shipping-events-eu.csv")

# Crear una copia para conservar los datos originales.
df_transformado = df.copy()


# =====================================================
# 2. NORMALIZACIÓN DE VARIABLES CATEGÓRICAS
# =====================================================

# Unificar los distintos formatos del estado de entrega
df_transformado["is_delivered"] = (
    df_transformado["is_delivered"]
    .astype("string")
    .str.strip()
    .str.lower()
    .map({
        "true": True,
        "yes": True,
        "1": True,
        "false": False,
        "no": False,
        "0": False
    })
)

# Unificar las distintas representaciones de euros
df_transformado["shipping_currency"] = (
    df_transformado["shipping_currency"]
    .astype("string")
    .str.strip()
    .str.upper()
    .replace({
        "EURO": "EUR",
        "€": "EUR"
    })
)


# =====================================================
# 3. CONVERSIÓN DE COLUMNAS DE FECHAS
# =====================================================

columnas_fecha = [
    "shipment_created_at",
    "first_in_transit_at",
    "first_delivery_attempt_at"
]

# Convertir las columnas a formato datetime con zona UTC
for columna in columnas_fecha:
    df_transformado[columna] = pd.to_datetime(
        df_transformado[columna],
        errors="coerce",
        utc=True
    )


# =====================================================
# 4. TRATAMIENTO DE TIEMPOS NEGATIVOS
# =====================================================

# Reemplazar los tiempos de transporte negativos por nulos
# Se conservan los registros completos.
df_transformado.loc[
    df_transformado["transit_time_hours"] < 0,
    "transit_time_hours"
] = float("nan")


# =====================================================
# 5. CREACIÓN DE VARIABLES TEMPORALES
# =====================================================

# Horas desde la creación del envío hasta el inicio del tránsito
df_transformado["horas_creacion_transito"] = (
    df_transformado["first_in_transit_at"]
    - df_transformado["shipment_created_at"]
).dt.total_seconds() / 3600


# Horas desde el inicio del tránsito hasta el primer intento
df_transformado["horas_transito_primer_intento"] = (
    df_transformado["first_delivery_attempt_at"]
    - df_transformado["first_in_transit_at"]
).dt.total_seconds() / 3600


# Horas desde la creación del envío hasta el primer intento
df_transformado["horas_creacion_primer_intento"] = (
    df_transformado["first_delivery_attempt_at"]
    - df_transformado["shipment_created_at"]
).dt.total_seconds() / 3600


# =====================================================
# 6. VALIDACIONES DE LAS TRANSFORMACIONES
# =====================================================

print("\nDimensiones después de transformar:")
print(df_transformado.shape)

print("\nValores de is_delivered:")
print(df_transformado["is_delivered"].value_counts(dropna=False))

print("\nValores de shipping_currency:")
print(df_transformado["shipping_currency"].value_counts(dropna=False))

print("\nValores nulos en las fechas:")
print(df_transformado[columnas_fecha].isna().sum())

print("\nTiempos negativos restantes:")
print((df_transformado["transit_time_hours"] < 0).sum())


# Validar que las nuevas variables temporales
# no contengan diferencias negativas.
columnas_tiempo = [
    "horas_creacion_transito",
    "horas_transito_primer_intento",
    "horas_creacion_primer_intento"
]

print("\nValores negativos en las nuevas variables:")

for columna in columnas_tiempo:
    print(
        columna,
        ":",
        (df_transformado[columna] < 0).sum()
    )

print("\nValores nulos en las nuevas variables:")
print(df_transformado[columnas_tiempo].isna().sum())

# Validaciones finales del dataset transformado

print("\n--- VALIDACIONES FINALES ---")

# Comprobar dimensiones
print("\nDimensiones:")
print(df_transformado.shape)

# Comprobar registros duplicados
print("\nRegistros duplicados:")
print(df_transformado.duplicated().sum())

# Comprobar order_id duplicados
print("\norder_id duplicados:")
print(df_transformado["order_id"].duplicated().sum())

# Comprobar valores de is_delivered
print("\nValores de is_delivered:")
print(df_transformado["is_delivered"].unique())

# Comprobar monedas
print("\nMonedas:")
print(df_transformado["shipping_currency"].unique())

# Comprobar tiempos negativos
print("\nTiempos de tránsito negativos:")
print((df_transformado["transit_time_hours"] < 0).sum())


# Exportar dataset transformado a CSV
df_transformado.to_csv(
    "data/processed/shipping_events_clean.csv",
    index=False
)

# Exportar dataset transformado a Parquet
df_transformado.to_parquet(
    "data/processed/shipping_events_clean.parquet",
    index=False
)

print("\nArchivos exportados correctamente.")


df_csv = pd.read_csv("data/processed/shipping_events_clean.csv")

df_parquet = pd.read_parquet("data/processed/shipping_events_clean.parquet")

print ("\nDimensiones CSV: ", df_csv.shape)
print ("Dimensiones Parquet: ", df_parquet.shape)

print("\nTipos de datos Parquet:")
print(df_parquet.dtypes)