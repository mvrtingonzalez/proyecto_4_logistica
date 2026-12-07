
import pandas as pd

# =====================================================
# 1. CARGA DEL DATASET
# =====================================================

df = pd.read_csv("data/raw/shipping-events-eu.csv")


# =====================================================
# 2. EXPLORACIÓN GENERAL
# =====================================================

print("\nPrimeros registros:")
print(df.head())

print("\nDimensiones del dataset:")
print(df.shape)

print("\nColumnas:")
print(df.columns.tolist())

print("\nInformación general:")
df.info()

print("\nValores nulos:")
print(df.isnull().sum())

print("\nPorcentaje de valores nulos:")
print((df.isnull().mean() * 100).round(2))

print("\nFilas duplicadas:")
print(df.duplicated().sum())

print("\norder_id duplicados:")
print(df["order_id"].duplicated().sum())


# =====================================================
# 3. EXPLORACIÓN DE VARIABLES CATEGÓRICAS
# =====================================================

columnas_categoricas = [
    "is_delivered",
    "shipping_currency",
    "carrier",
    "service_type",
    "origin_country",
    "origin_city",
    "dest_country",
    "dest_city",
    "last_status_code",
    "last_status_message",
    "dest_region_type"
]

for columna in columnas_categoricas:
    print(f"\nValores de {columna}:")
    print(df[columna].value_counts(dropna=False))


# =====================================================
# 4. EXPLORACIÓN DE VARIABLES NUMÉRICAS
# =====================================================

columnas_numericas = [
    "transit_time_hours",
    "route_distance_km",
    "shipping_cost",
    "delivery_attempts_count",
    "sla_hours_limit"
]

print("\nEstadísticas de variables numéricas:")
print(df[columnas_numericas].describe())

print("\nFrecuencia de intentos de entrega:")
print(
    df["delivery_attempts_count"]
    .value_counts(dropna=False)
    .sort_index()
)


# =====================================================
# 5. REVISIÓN DE VARIABLES TEMPORALES
# =====================================================

columnas_fecha = [
    "shipment_created_at",
    "first_in_transit_at",
    "first_delivery_attempt_at"
]

print("\nTipos de datos de las fechas:")
print(df[columnas_fecha].dtypes)

print("\nValores nulos en las fechas:")
print(df[columnas_fecha].isnull().sum())


# =====================================================
# 6. EXPLORACIÓN DE INDICADORES LOGÍSTICOS
# =====================================================

columnas_indicadores = [
    "has_delay_flag",
    "has_exception_flag",
    "has_customs_issue",
    "has_bad_address",
    "has_damage_flag",
    "has_lost_flag",
    "has_destroyed_flag",
    "has_on_hold_flag",
    "is_late_flag"
]

for columna in columnas_indicadores:
    print(f"\nDistribución de {columna}:")
    print(df[columna].value_counts(dropna=False))
