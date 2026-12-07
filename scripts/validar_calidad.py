
import pandas as pd
from pathlib import Path
import great_expectations as gx


# ============================================================
# 1. CONFIGURACIÓN Y CARGA DE DATOS
# ============================================================

# Obtener la carpeta principal del proyecto.
project_path = Path(__file__).resolve().parents[1]

# Construir la ruta del archivo Parquet que vamos a validar.
file_path = (
    project_path
    / "data"
    / "processed"
    / "shipping_events_clean.parquet"
)

# Leer los datos utilizando Pandas.
df = pd.read_parquet(file_path)

print("Dimensiones del dataset:", df.shape)


# ============================================================
# 2. DEFINICIÓN DEL ESQUEMA ESPERADO
# ============================================================

# Definir los nombres y tipos de datos que esperamos encontrar.
# Esto nos permite comprobar que las columnas tengan
# la estructura correcta.

expected_dtypes = {
    "order_id": "int64",
    "customer_id": "float64",
    "dest_city": "str",
    "dest_country": "str",
    "origin_city": "str",
    "origin_country": "str",
    "carrier": "str",
    "carrier_code": "int64",
    "service_type": "str",
    "shipment_created_at": "datetime64[us, UTC]",
    "is_delivered": "bool[pyarrow]",
    "transit_time_hours": "float64",
    "delivery_attempts_count": "int64",
    "first_in_transit_at": "datetime64[us, UTC]",
    "first_delivery_attempt_at": "datetime64[us, UTC]",
    "has_customs_issue": "int64",
    "has_exception_flag": "int64",
    "has_delay_flag": "int64",
    "has_bad_address": "int64",
    "dest_latitude": "float64",
    "dest_longitude": "float64",
    "route_distance_km": "float64",
    "shipping_cost": "float64",
    "shipping_currency": "string",
    "last_status_code": "int64",
    "last_status_message": "str",
    "has_damage_flag": "int64",
    "has_lost_flag": "int64",
    "has_destroyed_flag": "int64",
    "has_on_hold_flag": "int64",
    "dest_region_type": "str",
    "sla_hours_limit": "int64",
    "is_late_flag": "int64",
    "horas_creacion_transito": "float64",
    "horas_transito_primer_intento": "float64",
    "horas_creacion_primer_intento": "float64"
}


# ============================================================
# 3. VALIDACIÓN DE TIPOS DE DATOS CON PANDAS
# ============================================================

# Comparar el tipo de dato real de cada columna
# con el tipo de dato que esperamos.

print("\n========== VALIDACIÓN DE TIPOS ==========")

type_results = {}

for column, expected_type in expected_dtypes.items():

    # Comprobar primero que la columna exista.
    if column not in df.columns:
        type_results[column] = False
        print(f"{column}: FAILED - Columna inexistente")
        continue

    actual_type = str(df[column].dtype)

    type_results[column] = actual_type == expected_type

    status = "SUCCESS" if type_results[column] else "FAILED"

    print(f"{column}: {status}")

# Comprobar si todos los tipos son correctos.
types_success = all(type_results.values())

print("----------------------------------------")
print("Resultado de tipos:", types_success)
print(
    "Tipos correctos:",
    sum(type_results.values()),
    "/",
    len(expected_dtypes)
)


# ============================================================
# 4. VALIDACIÓN DE VALORES NULOS CON PANDAS
# ============================================================

# Identificar cuántos valores nulos existen en cada columna.

print("\n========== VALIDACIÓN DE NULOS ==========")

null_counts = df.isnull().sum()

for column, total_nulls in null_counts.items():

    if total_nulls > 0:
        print(f"{column}: {total_nulls} nulos")

print("----------------------------------------")
print("Total de valores nulos:", null_counts.sum())


# ============================================================
# 5. VALIDACIÓN DE CONSISTENCIA ENTRE FECHAS
# ============================================================

# Comprobar que el primer intento de entrega no ocurra
# antes de la fecha de creación del envío.
#
# Las filas sin fecha de primer intento no se evalúan aquí.

print("\n========== CONSISTENCIA DE FECHAS ==========")

invalid_dates = df[
    df["first_delivery_attempt_at"].notna()
    & (
        df["first_delivery_attempt_at"]
        < df["shipment_created_at"]
    )
]

dates_success = len(invalid_dates) == 0

print(
    "Primer intento anterior a la creación:",
    len(invalid_dates)
)

print("Resultado de fechas:", dates_success)
print("--------------------------------------------")


# ============================================================
# 6. CONFIGURACIÓN DEL CONTEXTO DE GREAT EXPECTATIONS
# ============================================================

# Recuperar el contexto de Great Expectations.
# Este contexto permite acceder a las configuraciones
# y reglas que tenemos guardadas en el proyecto.

context = gx.get_context(
    mode="file",
    project_root_dir=str(project_path)
)

print("\nContexto:", type(context).__name__)


# ============================================================
# 7. CONEXIÓN CON LOS DATOS Y CREACIÓN DEL BATCH
# ============================================================

# Recuperar el Data Source registrado anteriormente.
data_source = context.data_sources.get("logistica_pandas")

# Recuperar el Data Asset que representa nuestro dataset.
data_asset = data_source.get_asset("shipping_events")

# Recuperar la definición del Batch.
batch_definition = data_asset.get_batch_definition(
    "shipping_events_batch"
)

# Entregar el DataFrame actual para realizar las validaciones.
batch = batch_definition.get_batch(
    batch_parameters={"dataframe": df}
)

print("Batch recuperado correctamente")


# ============================================================
# 8. RECUPERACIÓN O CREACIÓN DE LA EXPECTATION SUITE
# ============================================================

# La Expectation Suite almacena las reglas de calidad.
# Primero comprobamos si ya existe para evitar duplicarlas.

suite_names = [
    existing_suite.name
    for existing_suite in context.suites.all()
]

if "shipping_events_quality" in suite_names:

    # Recuperar la suite guardada anteriormente.
    suite = context.suites.get("shipping_events_quality")

    print("\nExpectation Suite recuperada correctamente")

    suite_exists = True

else:

    # Crear una suite nueva si todavía no existe.
    suite = gx.ExpectationSuite(
        name="shipping_events_quality"
    )

    print("\nExpectation Suite nueva creada")

    suite_exists = False


# ============================================================
# 9. DEFINICIÓN DE REGLAS DE CALIDAD CON GX
# ============================================================

# Cada Expectation representa una condición que los datos
# deben cumplir para considerarse válidos.

expectations = [

    # 9.1 - Comprobar que existan las 36 columnas esperadas.
    gx.expectations.ExpectTableColumnsToMatchSet(
        column_set=list(expected_dtypes.keys()),
        exact_match=True
    ),

    # 9.2 - order_id debe ser de tipo entero.
    gx.expectations.ExpectColumnValuesToBeOfType(
        column="order_id",
        type_="int64"
    ),

    # 9.3 - order_id no debe contener valores nulos.
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="order_id"
    ),

    # 9.4 - order_id debe ser único.
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="order_id"
    ),

    # 9.5 - El costo de envío no puede ser negativo.
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="shipping_cost",
        min_value=0
    ),

    # 9.6 - La cantidad de intentos no puede ser negativa.
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="delivery_attempts_count",
        min_value=0
    ),

    # 9.7 - La distancia de la ruta debe ser mayor que cero.
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="route_distance_km",
        min_value=0,
        strict_min=True
    ),

    # 9.8 - La moneda debe ser EUR.
    gx.expectations.ExpectColumnValuesToBeInSet(
        column="shipping_currency",
        value_set=["EUR"]
    ),

    # 9.9 - El estado de entrega debe ser booleano.
    gx.expectations.ExpectColumnValuesToBeInSet(
        column="is_delivered",
        value_set=[True, False]
    ),

    # 9.10 - El primer intento no puede ser anterior
    # a la fecha de creación del envío.
    gx.expectations.ExpectColumnPairValuesAToBeGreaterThanB(
        column_A="first_delivery_attempt_at",
        column_B="shipment_created_at",
        or_equal=True,
        ignore_row_if="either_value_is_missing"
    )
]


# ============================================================
# 10. VALIDACIÓN DE FLAGS
# ============================================================

# Estas columnas representan indicadores de incidencias.
# Sus únicos valores permitidos son 0 y 1.

flag_columns = [
    "has_customs_issue",
    "has_exception_flag",
    "has_delay_flag",
    "has_bad_address",
    "has_damage_flag",
    "has_lost_flag",
    "has_destroyed_flag",
    "has_on_hold_flag",
    "is_late_flag"
]

# Crear automáticamente una regla para cada indicador.
flag_expectations = [
    gx.expectations.ExpectColumnValuesToBeInSet(
        column=column,
        value_set=[0, 1]
    )
    for column in flag_columns
]

# Incorporar las reglas a la lista principal.
expectations.extend(flag_expectations)


# ============================================================
# 11. VALIDACIÓN DE COLUMNAS OBLIGATORIAS
# ============================================================

# Algunas columnas pueden contener nulos legítimamente.
# Por eso las excluimos de la regla de obligatoriedad.

nullable_columns = [
    "customer_id",
    "transit_time_hours",
    "first_delivery_attempt_at",
    "horas_transito_primer_intento",
    "horas_creacion_primer_intento"
]

# Todas las demás columnas deben contener valores.
# order_id se excluye porque ya tiene su propia regla.

required_columns = [
    column
    for column in df.columns
    if column not in nullable_columns
    and column != "order_id"
]

# Crear una expectativa de no nulos para cada columna obligatoria.
null_expectations = [
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column=column
    )
    for column in required_columns
]

# Agregar estas reglas a la lista principal.
expectations.extend(null_expectations)


# ============================================================
# 12. GUARDADO O REUTILIZACIÓN DE LAS REGLAS
# ============================================================

# Si la suite no existe, agregamos las reglas y la guardamos.
# Si ya existe, la reutilizamos sin duplicar expectativas.

if not suite_exists:

    for expectation in expectations:
        suite.add_expectation(expectation)

    suite = context.suites.add_or_update(suite)

    print("\nExpectation Suite guardada correctamente")

else:

    print("\nSe reutilizará la suite existente")


# ============================================================
# 13. EJECUCIÓN DE LAS VALIDACIONES
# ============================================================

# Great Expectations ejecuta las reglas guardadas
# sobre el Batch que contiene nuestro DataFrame.

validation_result = batch.validate(
    expect=suite
)


# ============================================================
# 14. RESUMEN DE RESULTADOS
# ============================================================

# Asignar un nombre comprensible a las primeras
# diez reglas principales de la suite.

nombres = [
    "Esquema de columnas",
    "order_id tipo entero",
    "order_id no nulo",
    "order_id único",
    "Costo de envío",
    "Intentos de entrega",
    "Distancia de ruta",
    "Moneda",
    "Estado de entrega",
    "Consistencia temporal"
]

print("\n========== RESUMEN DE GREAT EXPECTATIONS ==========")

# Mostrar el resultado de cada una de las diez reglas principales.
for nombre, resultado in zip(
    nombres,
    validation_result.results
):

    estado = "SUCCESS" if resultado.success else "FAILED"

    print(f"{nombre}: {estado}")

print("--------------------------------------------------")

# Mostrar los resultados generales de las validaciones.
print("Resultado de tipos:", types_success)
print("Resultado de fechas:", dates_success)
print("Resultado de GX:", validation_result.success)

# El resultado general exige que las tres comprobaciones
# hayan terminado correctamente.
overall_success = (
    types_success
    and dates_success
    and validation_result.success
)

print("Resultado general:", overall_success)
print("Total de reglas GX:", len(validation_result.results))

print("==================================================")
if not overall_success:
    raise ValueError("La validación de calidad de datos ha fallado.")
