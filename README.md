# 🚚 Pipeline de Ingeniería de Datos – Logística

Proyecto de ingeniería de datos enfocado en el procesamiento y análisis de información logística. A partir de un conjunto de datos en formato CSV, se desarrolla un pipeline que permite extraer, limpiar, transformar y validar los datos, asegurando su calidad y consistencia.

El proyecto busca estructurar y organizar la información logística mediante diferentes etapas de procesamiento, permitiendo convertir datos sin procesar en información preparada para su posterior análisis.

## 🎯 Objetivo del proyecto

El objetivo principal de este proyecto es desarrollar un proceso integral de ingeniería de datos, desde la obtención de los datos originales hasta la generación de información limpia, organizada y preparada para su análisis.

Se busca transformar datos logísticos en información útil que permita identificar problemas, detectar oportunidades de mejora y apoyar la toma de decisiones dentro de las empresas. De esta manera, una organización podría analizar sus operaciones, reconocer posibles fallas en sus procesos y establecer acciones correctivas para mejorar su rendimiento.

## 🛠️ Tecnologías utilizadas

El proyecto utiliza diferentes herramientas y tecnologías para desarrollar cada etapa del proceso de ingeniería de datos:

| Tecnología | Función dentro del proyecto |
|---|---|
| **Python** 🐍 | Lenguaje utilizado para la exploración, limpieza y transformación de los datos. |
| **Pandas** | Biblioteca de Python utilizada para manipular, analizar y transformar los datos provenientes del archivo CSV. |
| **Great Expectations** 🔍 | Herramienta utilizada para implementar validaciones automáticas de calidad de datos, permitiendo comprobar reglas y condiciones definidas sobre la información procesada. |
| **Apache Airflow** ⚙️ | Herramienta de orquestación utilizada para coordinar las tareas del pipeline, establecer dependencias entre ellas y supervisar su ejecución. |
| **Google BigQuery** ☁️ | Almacén de datos en la nube utilizado para almacenar la información procesada y realizar consultas mediante SQL. |
| **dbt (Data Build Tool)** 🔄 | Herramienta utilizada para desarrollar modelos analíticos mediante SQL, organizando las transformaciones en las capas Staging, Intermediate y Marts. |
| **PostgreSQL** 🐘 | Sistema de gestión de bases de datos utilizado durante la etapa inicial de desarrollo para el almacenamiento y trabajo local con los datos. |
| **Power BI** 📊 | Herramienta de visualización utilizada para conectar los datos procesados y desarrollar dashboards que facilitan el análisis de la información logística. |

## 🏗️ Arquitectura del proyecto

La arquitectura del proyecto está organizada en diferentes etapas que permiten transformar los datos originales en información estructurada y preparada para el análisis.

![Arquitectura general del proyecto](docs/imagenes/Diagrama_Arquitectura_logistica.png)

El proceso comienza con el archivo `shipping_events.csv`, que contiene los datos logísticos originales. Posteriormente, la información pasa por las siguientes etapas:

1. **Procesamiento de datos:** mediante Python y Pandas se realiza la exploración, limpieza y transformación de los datos, preparando la información para las siguientes etapas.

2. **Validación de calidad:** se utiliza Great Expectations para ejecutar validaciones automáticas que permiten comprobar la calidad, consistencia y cumplimiento de las reglas definidas para los datos.

3. **Almacenamiento en Data Warehouse:** los datos procesados y validados se cargan en Google BigQuery, donde quedan almacenados para su posterior consulta y transformación.

4. **Modelado de datos:** mediante dbt se desarrollan modelos analíticos utilizando SQL, organizando las transformaciones en cuatro grupos: Staging, Intermediate, Dimensions y Marts. Esto permite preparar, estructurar y relacionar la información para facilitar su análisis y consumo posterior.

5. **Visualización y análisis:** finalmente, Power BI se conecta a los datos modelados para desarrollar dashboards que presentan indicadores, gráficos y métricas de manera intuitiva, facilitando la interpretación de la información logística.

**Orquestación del proceso:** Apache Airflow coordina la ejecución de las diferentes tareas del pipeline, gestionando sus dependencias y supervisando su funcionamiento.

## 📂 Fuente de datos

Para el desarrollo del proyecto se utilizó un conjunto de datos público en formato CSV, denominado `shipping_events.csv`, que contiene información relacionada con operaciones de transporte y envíos logísticos.

El dataset representa los diferentes envíos realizados por cuatro empresas de logística a través de seis rutas diferentes, proporcionando información detallada sobre el comportamiento y desarrollo de cada operación.

El conjunto de datos contiene **45.649 registros y 33 columnas originales**, donde cada registro representa un envío e incluye información sobre distintos aspectos del proceso logístico, tales como:

- **Información del envío:** identificador de pedido y fechas asociadas a su creación y entrega.
- **Empresas transportistas:** identificación de las compañías encargadas de realizar los envíos.
- **Servicios logísticos:** tipos de servicios utilizados para transportar los pedidos.
- **Información de las rutas:** ciudades y países de origen y destino, además de la distancia recorrida.
- **Costos de transporte:** valores asociados al costo de cada envío.
- **Tiempos de entrega:** duración del transporte, intentos de entrega y cumplimiento de los tiempos establecidos.
- **Incidencias logísticas:** retrasos, problemas de aduana, direcciones incorrectas, excepciones y posibles pérdidas de envíos.

Esta información permite analizar diferentes aspectos del rendimiento logístico, comparar el desempeño de las empresas transportistas, evaluar los costos de transporte y estudiar el cumplimiento de los tiempos de entrega.

## ⚙️ Proceso de ingeniería de datos

El proceso de ingeniería de datos se divide en cuatro etapas principales, desde la transformación de los datos originales hasta su almacenamiento y modelado analítico.

### 🐍 1. Procesamiento y transformación con Python y Pandas

En primer lugar, se realizó un análisis exploratorio del dataset para conocer su estructura, identificar posibles inconsistencias y comprender el contenido de sus variables.

Posteriormente, se desarrolló un script en Python utilizando Pandas para realizar la limpieza y transformación de los datos. Entre los principales procesos implementados se encuentran:

- **Normalización de valores:** se unificaron distintas representaciones de variables categóricas. Por ejemplo, los valores `TRUE`, `true`, `yes` y `1` se transformaron en un mismo valor booleano. También se estandarizaron las representaciones de la moneda euro.
- **Conversión de fechas:** las columnas temporales se convirtieron al formato `datetime`, utilizando la zona horaria UTC.
- **Tratamiento de valores inconsistentes:** los tiempos de tránsito negativos se reemplazaron por valores nulos, conservando los registros originales.
- **Creación de nuevas variables:** se calcularon nuevas columnas para medir las horas transcurridas entre la creación del envío, el inicio del tránsito y el primer intento de entrega.
- **Validaciones posteriores:** se comprobaron las dimensiones del dataset, los registros duplicados, los identificadores de pedidos repetidos, los valores normalizados y la presencia de tiempos negativos.

Finalmente, el dataset transformado se exportó en dos formatos: **CSV y Parquet**, generando los archivos `shipping_events_clean.csv` y `shipping_events_clean.parquet`, que quedaron preparados para las siguientes etapas del pipeline.

### 🔍 2. Validación de calidad con Great Expectations

Una vez finalizada la transformación, el dataset se sometió a un proceso de validación de calidad utilizando **Great Expectations**, con el objetivo de comprobar que la información cumpliera con las condiciones necesarias antes de continuar con el pipeline.

Para ello, se implementaron diferentes controles de calidad:

- **Validación del esquema:** comprobación de que el dataset contenga las 36 columnas esperadas.
- **Tipos de datos:** verificación de que las columnas tengan los tipos de datos definidos.
- **Valores nulos:** identificación de valores faltantes y comprobación de que las columnas obligatorias no contengan nulos.
- **Unicidad:** comprobación de que `order_id` no contenga valores duplicados.
- **Rangos válidos:** verificación de que los costos y la cantidad de intentos de entrega no sean negativos, y que las distancias de las rutas sean mayores que cero.
- **Consistencia de valores:** comprobación de que la moneda esté normalizada a `EUR`, que el estado de entrega tenga valores booleanos y que los indicadores de incidencias utilicen únicamente `0` y `1`.
- **Consistencia temporal:** verificación de que el primer intento de entrega no ocurra antes de la creación del envío.

Además, se incorporaron comprobaciones complementarias con Pandas para revisar los tipos de datos, los valores nulos y la consistencia entre fechas.

Las reglas de calidad se organizaron en una **Expectation Suite**, denominada `shipping_events_quality`, que permite almacenar y reutilizar las validaciones definidas.

Finalmente, el proceso ejecuta las comprobaciones y genera un resultado general. Si alguna validación falla, se detiene la ejecución mediante un error, evitando que los datos continúen hacia las siguientes etapas sin cumplir los controles establecidos.

### ☁️ 3. Almacenamiento en Google BigQuery

Una vez finalizados los procesos de transformación y validación, los datos se cargaron en **Google BigQuery**, utilizando el archivo `shipping_events_clean.parquet` como fuente de entrada.

Para realizar esta operación se desarrolló un script en Python utilizando la biblioteca de Google Cloud BigQuery, que permite automatizar la transferencia de los datos desde el entorno local hacia el Data Warehouse en la nube.

El proceso contempla las siguientes acciones:

- **Configuración del destino:** se definió el proyecto `logistica-data-engineering`, el dataset `logistica_dw` y la tabla `shipping_events`.
- **Verificación del archivo:** antes de iniciar la carga, el script comprueba que el archivo Parquet exista.
- **Carga de información:** se utiliza el método `load_table_from_file` para transferir los datos hacia BigQuery.
- **Configuración de escritura:** se estableció `WRITE_TRUNCATE`, lo que permite reemplazar el contenido anterior de la tabla en cada ejecución, evitando acumular registros duplicados entre cargas.
- **Verificación de resultados:** una vez finalizada la operación, se consulta la tabla de destino para comprobar la cantidad de registros cargados.

**Tabla de datos cargada en Google BigQuery:**

![Tabla shipping_events en Google BigQuery](docs/imagenes/bigquery_shipping_events.png)

Como resultado, se logró almacenar **45.649 registros** en la tabla `shipping_events` de BigQuery, dejando la información disponible para las siguientes transformaciones analíticas.

### 🔄 4. Transformación y modelado con dbt

Una vez almacenados los datos en BigQuery, se utilizó **dbt (Data Build Tool)** para desarrollar las transformaciones SQL y organizar la información mediante diferentes grupos de modelos, cada uno con una responsabilidad específica:

![Modelo de transformaciones dbt](docs/imagenes/Modelo_dbt.png)

- **Staging:** contiene el modelo `stg_shipping_events`, encargado de seleccionar y organizar las columnas provenientes de la tabla original `shipping_events`, estableciendo una primera estructura para las transformaciones posteriores.

- **Intermediate:** contiene tres modelos (`int_delivery_performance`, `int_shipping_costs` e `int_carrier_performance`), donde se desarrollan transformaciones intermedias relacionadas con el rendimiento de las entregas, los costos de transporte y el desempeño de las empresas transportistas.

- **Dimensions:** contiene cuatro modelos dimensionales (`dim_transportista`, `dim_servicio`, `dim_pais` y `dim_ruta`), que permiten organizar la información descriptiva de las operaciones logísticas.

- **Marts:** contiene la tabla de hechos `fact_envios` y ocho modelos analíticos adicionales, destinados a facilitar el análisis de costos, rutas, transportistas, servicios y cumplimiento de entregas.

En total, se desarrollaron **17 modelos dbt y 22 pruebas de datos**, organizando la información para facilitar su consulta y posterior utilización en Power BI.


## ⚙️ Orquestación con Apache Airflow

Para coordinar y automatizar las diferentes etapas del pipeline se utilizó **Apache Airflow**, mediante la creación de un DAG denominado `pipeline_logistica_bigquery`.

![Flujo de ejecución del DAG de Airflow](docs/imagenes/Flujo_ejecucion_airflow.png)

Este DAG permite establecer el orden de ejecución de las tareas, gestionar sus dependencias y supervisar el funcionamiento general del proceso.

Se definieron cuatro tareas principales:

1. **`transformar_datos`:** ejecuta el script `transformaciones.py`, encargado de realizar la limpieza y transformación del dataset mediante Python y Pandas.

2. **`validar_calidad`:** ejecuta `validar_calidad.py`, donde se realizan las comprobaciones de calidad utilizando Great Expectations.

3. **`cargar_bigquery`:** ejecuta `cargar_bigquery.py`, encargado de cargar los datos procesados y validados en Google BigQuery.

4. **`ejecutar_dbt_bigquery`:** ejecuta `dbt build` sobre el proyecto `dbt_logistica_bigquery`, realizando las transformaciones y pruebas de los modelos directamente en BigQuery.

**Dependencias y control de ejecución**

Las tareas se encuentran conectadas de manera secuencial, de modo que cada una depende de la finalización exitosa de la anterior:

`transformar_datos` → `validar_calidad` → `cargar_bigquery` → `ejecutar_dbt_bigquery`

Si una tarea falla, las siguientes no continúan con su ejecución normal, evitando que el pipeline avance con información que no haya completado correctamente la etapa anterior.

Además, se configuraron mecanismos de control y supervisión:

- **Reintentos automáticos:** cada tarea dispone de hasta dos reintentos adicionales en caso de fallo, con un intervalo de un minuto entre ellos.
- **Notificación de errores:** se implementó una función de callback que registra información sobre la tarea que falló, el DAG y la fecha de ejecución.
- **Supervisión:** Airflow permite consultar el estado de las tareas y revisar sus registros (*logs*) para identificar posibles errores.
**Configuración de ejecución:** actualmente, el DAG está configurado para ejecutarse manualmente (`schedule=None`). Esto permite iniciar el pipeline desde la interfaz de Airflow cuando sea necesario, sin establecer una programación periódica.

![Ejecución del DAG de Airflow](docs/imagenes/ejecucion_airflow.png)

Como resultado, se logró ejecutar el DAG correctamente, completando las cuatro tareas con estado `Success`.

## 📊 Dashboard y visualización con Power BI

Para la etapa de visualización y análisis se utilizó **Power BI**, conectándolo con Google BigQuery mediante el modo **Importar**. Esta conexión permite cargar los datos almacenados en el Data Warehouse y utilizarlos dentro del modelo de datos de Power BI para desarrollar dashboards interactivos.

### 🗂️ Modelo de datos

Para construir el modelo de datos se utilizaron cinco tablas provenientes de BigQuery:

- **fact_envios:** tabla de hechos central que contiene la información de los envíos, sus costos, tiempos de entrega, estados e incidencias logísticas.
- **dim_transportista:** contiene información de las empresas transportistas.
- **dim_servicio:** almacena los tipos de servicios logísticos.
- **dim_pais:** contiene información de los países de origen y destino.
- **dim_ruta:** almacena información de las rutas, incluyendo las ciudades y países de origen y destino.

Estas tablas se organizaron mediante un **esquema estrella**, utilizando relaciones entre la tabla de hechos y las dimensiones para facilitar el análisis de la información.

![Modelo dimensional de Power BI](docs/imagenes/modelo_dimensional.png)

### 📦 1. Resumen general de operaciones logísticas

Esta página ofrece una visión global del desempeño de las operaciones logísticas, presentando indicadores relacionados con el volumen de envíos, la eficiencia operativa, la puntualidad y los costos:

![Resumen general](docs/imagenes/Resumen_logistico.png)

- **Volumen y efectividad global:** Se gestionaron un total de **45.649 envíos**, de los cuales **41.866 fueron entregados** (**91,71 %**). Los **3.783 envíos restantes** no fueron entregados, representando el **8,29 %**.
- **Tasa de retrasos:** Registra un **5,56 %** sobre el total de operaciones.
- **Cumplimiento general del SLA:** Alcanza un **67,92 %**, lo que indica que aproximadamente dos tercios de los envíos cumplen con los tiempos de servicio establecidos.
- **Retrasos por transportista:** **FedExEurope** registra la mayor cantidad de retrasos en valor absoluto con **977 casos**, seguida de **RoyalMail** con **917**, **TNTExpress** con **342** y **DPD** con **301**.
- **Costo promedio:** El costo unitario promedio se sitúa en **8,22 EUR por envío**.

Esta página permite diagnosticar la efectividad general de la red logística, identificar posibles problemas operativos y obtener una visión inicial del comportamiento de los envíos antes de profundizar en los análisis por transportista, ruta y país.

### 🚚 2. Análisis de transportistas

Esta página evalúa el desempeño operativo de las cuatro empresas transportistas (**DPD**, **FedExEurope**, **TNTExpress** y **RoyalMail**), considerando aspectos como el volumen de envíos, la puntualidad, los intentos de entrega, los costos y las incidencias logísticas:

![Análisis de transportistas](docs/imagenes/Transportistas.png)

- **Volumen de envíos:** **FedExEurope** se posiciona como el transportista con mayor cantidad de envíos gestionados.
- **Tasa de retrasos:** **RoyalMail** registra la mayor tasa de retrasos, con un **10,10 %**, mientras que **DPD** presenta la menor, con un **3,22 %**.
- **Intentos de entrega:** El promedio de intentos necesarios para completar una entrega se mantiene entre **1,33 y 1,40** según el transportista, con una media general de **1,37**.
- **Costo promedio y cumplimiento del SLA:** Se utiliza un gráfico de dispersión con línea de tendencia para comparar el costo promedio por envío con el cumplimiento de los niveles de servicio. Los costos presentan variaciones reducidas (aproximadamente entre **8,19 y 8,23 EUR**), mientras que el cumplimiento del SLA muestra diferencias amplias (entre el **51 % y el 85 %**):
  - **DPD** destaca por alcanzar el mayor cumplimiento del SLA, aproximadamente un **85 %**, con un costo promedio cercano a **8,22 EUR**.
  - **RoyalMail** presenta el menor cumplimiento, aproximadamente un **51 %**, pese a registrar el costo promedio más bajo, cercano a **8,19 EUR**.
  - **FedExEurope** y **TNTExpress** presentan costos promedio cercanos a **8,23 EUR**, con niveles de cumplimiento intermedios, entre el **66 % y el 69 %**.
- **Incidencias operativas:** Se analizan los problemas relacionados con aduanas, envíos perdidos y direcciones incorrectas:
  - **Problemas aduaneros:** Constituyen la principal incidencia entre los transportistas, con porcentajes que oscilan entre el **7,84 % y el 8,91 %**.
  - **Direcciones incorrectas:** **RoyalMail** presenta un porcentaje del **4,98 %**, destacando significativamente frente al resto de los operadores.
  - **Envíos perdidos:** Representan la menor incidencia global, con valores entre el **0,93 % y el 1,15 %**.

Esta vista permite comparar el rendimiento de las empresas transportistas, identificar diferencias en sus niveles de puntualidad y reconocer las principales incidencias que afectan sus operaciones.

### 🗺️ 3. Análisis de rutas logísticas

Esta página evalúa el comportamiento operativo de las **seis rutas principales de distribución**, considerando distancias recorridas, costos de transporte, tiempos de entrega, retrasos e incidencias logísticas:

![Análisis de rutas](docs/imagenes/Rutas.png)

- **Métricas generales:** Se analizan seis rutas, con una distancia promedio de **847,77 km** y una tasa global de retrasos del **5,56 %**.
- **Tasa de retrasos por ruta:** Los valores presentan un comportamiento homogéneo, oscilando entre el **5,24 % y el 5,90 %**. La ruta **Prague → Brno** registra la mayor tasa (**5,90 %**), seguida de **Valencia → Zurich** (**5,74 %**).
- **Costo promedio por envío:** La ruta **Lyon → Hamburg** presenta el mayor costo promedio, con **14,3 EUR**, seguida de **Turin → Porto** (**10,8 EUR**) y **Antwerp → Krakow** (**10,4 EUR**). Por otro lado, **Valencia → Zurich** registra el menor costo promedio, con **4,0 EUR**.
- **Distancia y costo promedio:** Mediante un gráfico de dispersión se analiza la relación entre la distancia recorrida y el costo promedio de los envíos. En general, los costos aumentan a medida que se incrementa la distancia, aunque existen desviaciones notables:
  - **Lyon → Hamburg** presenta un costo de **14,3 EUR**, superior al comportamiento esperado según su distancia.
  - **Valencia → Zurich** registra un costo promedio de **4,0 EUR**, muy por debajo de la tendencia considerando su distancia aproximada de **1.134 km**.
- **Incidencias por ruta:** **Valencia → Zurich** encabeza el volumen total de incidencias con **3.554 casos**, seguida de **Antwerp → Krakow** (**3.476**) y **Geneva → Marseille** (**3.126**).

Estos resultados permiten comparar la eficiencia económica de las rutas, identificar diferencias en sus costos de transporte y reconocer aquellas que acumulan mayor volumen de incidencias.

### 🌍 4. Análisis logístico por país

Esta página evalúa el comportamiento de las operaciones logísticas según el país de destino (**CZ**, **PT**, **DE**, **CH**, **PL** y **FR**), considerando volumen, costos de transporte, costo por kilómetro y cumplimiento del SLA:

![Análisis de paises](docs/imagenes/Paises.png)

- **Indicadores generales:** Se analizan seis países sobre un total de **45.649 envíos**, con un cumplimiento global del SLA del **67,92 %** y un costo promedio de **8,22 EUR por envío**.
- **Volumen de envíos por país:** Distribución equilibrada. República Checa (**CZ**) registra el mayor volumen, con **7.723 envíos**, seguida de Portugal (**PT**), con **7.653**. Francia (**FR**) presenta el menor volumen, con **7.441**.
- **Costo promedio por kilómetro:** República Checa (**CZ**) registra el mayor valor (**0,025 EUR/km**), seguida de Francia (**FR**) con **0,016** y Alemania (**DE**) con **0,015**. Suiza (**CH**) presenta el menor costo unitario por km (**0,004**).
- **Cumplimiento del SLA por país:** Presenta diferencias reducidas, entre el **67,13 % y el 68,75 %**. Portugal (**PT**) alcanza el mayor cumplimiento (**68,75 %**), seguido de Alemania (**DE**) (**68,39 %**). Suiza (**CH**) registra el menor resultado (**67,13 %**).
- **Costo promedio vs. Cumplimiento del SLA:** El gráfico de dispersión muestra diferencias moderadas en el cumplimiento del SLA (en un rango acotado entre el 67,0 % y el 69,0 %):
  - **Portugal (PT)** alcanza el mayor cumplimiento del SLA, aproximadamente un **68,8 %**, con un costo promedio cercano a **10,8 EUR**.
  - **Alemania (DE)** presenta el mayor costo promedio, aproximadamente **14,3 EUR**, con un cumplimiento cercano al **68,4 %**.
  - **Polonia (PL)** queda por debajo de la tendencia con un cumplimiento aproximado del **67,3 %** y un costo promedio cercano a **10,4 EUR**.
  - **Suiza (CH)** presenta el menor cumplimiento, aproximadamente un **67,1 %**, junto con el costo promedio más bajo (**4,0 EUR**).

Esta vista permite comparar el comportamiento logístico entre los distintos destinos y evaluar el nivel de cumplimiento de los tiempos de servicio en cada país.

### 💰 5. Análisis de costos logísticos

Esta página profundiza en la estructura económica de las operaciones, evaluando los costos acumulados y los costos promedio según el transportista, el país de destino y el tipo de servicio utilizado:

![Análisis de costos](docs/imagenes/Costos.png)

- **Indicadores financieros generales:**
  - **Costo total logístico:** **375.094 EUR**.
  - **Costo promedio por envío:** **8,22 EUR**.
  - **Líderes de gasto acumulado:** **FedExEurope** (transportista) y **Alemania (DE)** (país).
- **Costo total por transportista:** **FedExEurope** concentra el mayor gasto con **148.715 EUR** (~39,6 % del costo total). Por su parte, **DPD** registra **76.793 EUR**, **TNTExpress** **75.241 EUR** y **RoyalMail** **74.345 EUR**.
- **Costo promedio por transportista:** Variación mínima entre operadores, desde **8,19 EUR** para **RoyalMail** hasta **8,23 EUR** para **TNTExpress**.
- **Distribución del costo total por país:** Alemania (**DE**) concentra el mayor costo acumulado con **109.062 EUR** (~29,1 % del total), seguida de Portugal (**PT**) con **83.015 EUR** y Polonia (**PL**) con **78.380 EUR**. En el extremo inferior se encuentran Francia (**FR**), República Checa (**CZ**) y Suiza (**CH**), con valores entre **30.000 y 38.000 EUR**.
- **Costo promedio por tipo de servicio:** Variación muy reducida entre modalidades. El servicio **Priority** presenta el mayor costo promedio (**8,25 EUR**), seguido de **Saver** (**8,23 EUR**) y **ExpressPlus** (**8,17 EUR**).

En conjunto, las cinco páginas del dashboard permiten analizar las operaciones logísticas desde distintas perspectivas, facilitando la identificación de patrones, diferencias de rendimiento y oportunidades de mejora relacionadas con los costos, la puntualidad y la calidad del servicio.

## 📁 Estructura del repositorio

El proyecto se encuentra organizado en diferentes carpetas y archivos, separando los datos, scripts de procesamiento, modelos de transformación, herramientas de orquestación y documentación.

```text
proyecto_4_logistica/
│
├── airflow_home/
│   └── dags/
│       ├── pipeline_logistica.py
│       └── pipeline_logistica_bigquery.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── dbt_logistica/
│   └── models/
│
├── dbt_logistica_bigquery/
│   └── models/
│
├── docs/
│   └── imagenes/
│
├── gx/
│   ├── expectations/
│   ├── checkpoints/
│   └── validation_definitions/
│
├── powerbi/
│   └── dashboard_logistica.pbix
│
├── scripts/
│   ├── analisis_exploratorio.py
│   ├── cargar_bigquery.py
│   ├── cargar_postgres.py
│   ├── transformaciones.py
│   └── validar_calidad.py
│
├── README.md
├── requirements.txt
├── requirements-airflow.txt
└── requirements-bigquery.txt
```

### 📂 Descripción de las carpetas

- **`airflow_home/`**: contiene los DAG utilizados para orquestar las tareas del pipeline.
- **`data/`**: almacena los datos originales en `raw/` y los datos procesados en `processed/`.
- **`dbt_logistica/`**: contiene la implementación inicial de dbt utilizando PostgreSQL.
- **`dbt_logistica_bigquery/`**: contiene la implementación final de dbt conectada a Google BigQuery.
- **`docs/`**: almacena los diagramas de arquitectura, modelos de datos y capturas del dashboard.
- **`gx/`**: contiene la configuración y las reglas de validación de calidad implementadas con Great Expectations.
- **`powerbi/`**: contiene el archivo `.pbix` del dashboard logístico.
- **`scripts/`**: contiene los scripts Python utilizados para la exploración, transformación, validación y carga de los datos.

### 📄 Archivos principales

- **`requirements.txt`**: dependencias generales del proyecto.
- **`requirements-airflow.txt`**: dependencias necesarias para el entorno de Airflow.
- **`requirements-bigquery.txt`**: dependencias utilizadas para la integración con BigQuery.
- **`README.md`**: documentación general del proyecto.

## 📈 Resultados y aprendizajes

### 🎯 Resultados obtenidos

Como resultado del desarrollo del proyecto, se logró implementar un pipeline de ingeniería de datos que permite procesar, validar, almacenar y transformar información logística, dejándola preparada para su análisis y visualización.

Entre los principales resultados obtenidos se destacan:

- **45.649 registros procesados:** se realizó la limpieza y transformación del dataset original, pasando de 33 a 36 columnas, incorporando nuevas variables relacionadas con los tiempos de entrega.

- **49 reglas de calidad implementadas:** se desarrollaron validaciones mediante Great Expectations para comprobar la estructura, los tipos de datos, los valores nulos, la unicidad y la consistencia de la información.

- **Almacenamiento en Google BigQuery:** se logró cargar correctamente los 45.649 registros procesados en el Data Warehouse, dejándolos disponibles para consultas y transformaciones posteriores.

- **17 modelos desarrollados con dbt:** se organizaron las transformaciones en diferentes grupos de modelos, incluyendo Staging, Intermediate, Dimensions y Marts, permitiendo estructurar la información para su análisis.

- **22 pruebas de datos con dbt:** se incorporaron controles para verificar la integridad y consistencia de los modelos desarrollados.

- **Pipeline orquestado con Apache Airflow:** se implementó un DAG con cuatro tareas secuenciales, cuya ejecución finalizó correctamente, completando todas las etapas del proceso.

- **Dashboard desarrollado en Power BI:** se construyeron cinco páginas de análisis interactivo para visualizar información relacionada con el rendimiento de los transportistas, las rutas, los países, los costos y el resumen general de las operaciones logísticas.

En conjunto, estos resultados permitieron construir un flujo de trabajo integral que transforma datos originales en información estructurada y preparada para apoyar el análisis del rendimiento logístico y la toma de decisiones.

### 📚 Aprendizajes adquiridos

El desarrollo de este proyecto permitió adquirir y fortalecer conocimientos en diferentes áreas de la ingeniería de datos, integrando herramientas y tecnologías utilizadas en procesos reales de procesamiento y análisis de información.

- **Python y Pandas:** aprendí a realizar análisis exploratorios de datos, examinar individualmente las columnas de un conjunto de datos, identificar valores inconsistentes, corregir registros y verificar que los tipos de datos sean adecuados. También comprendí la importancia de conservar la integridad de la información durante las transformaciones.

- **Calidad de datos:** comprendí que la calidad de los datos es fundamental antes de realizar cualquier análisis, ya que la información puede contener valores incorrectos, inconsistencias, duplicados o datos faltantes. Aprendí a implementar reglas de validación automáticas mediante Great Expectations para comprobar que los datos cumplan las condiciones establecidas antes de continuar con el pipeline.

- **Google BigQuery:** aprendí a trabajar con un Data Warehouse en la nube, realizar cargas de información desde un entorno local y almacenar los datos para recuperarlos posteriormente mediante consultas SQL. También comprendí la importancia de definir correctamente los destinos de almacenamiento y las estrategias de carga.

- **SQL y dbt:** aprendí a organizar los datos mediante diferentes modelos y capas, separando las etapas de preparación, transformación y análisis. Comprendí cómo reutilizar modelos mediante referencias, construir tablas de hechos y dimensiones, y aplicar pruebas para comprobar la integridad y consistencia de los resultados.

- **Modelado dimensional:** comprendí cómo organizar la información mediante tablas de hechos y dimensiones, utilizando un esquema estrella para facilitar las consultas y el análisis de los datos desde diferentes perspectivas.

- **Apache Airflow:** aprendí a orquestar diferentes tareas dentro de un pipeline, estableciendo dependencias para controlar el orden de ejecución. También comprendí la importancia de los reintentos, la supervisión de tareas y los registros de ejecución para identificar y gestionar posibles errores.

- **Power BI:** aprendí a conectar una herramienta de visualización con un Data Warehouse, construir un modelo de datos y desarrollar dashboards mediante gráficos e indicadores. Comprendí la importancia de presentar la información de manera clara para facilitar su interpretación y apoyar la toma de decisiones.

- **Ingeniería de datos:** comprendí que un pipeline representa un flujo completo de información que abarca desde la extracción y el procesamiento de los datos hasta su validación, almacenamiento, transformación y visualización. Esto me permitió entender la importancia de construir procesos organizados, reutilizables y controlados.


## 🚀 Instalación y ejecución

A continuación, se describen los pasos necesarios para instalar las dependencias, configurar las conexiones y ejecutar el proyecto.

### 📋 1. Requisitos previos

Antes de comenzar, es necesario contar con las siguientes herramientas:

- Python 3 y pip.
- Git.
- Ubuntu o WSL.
- Google Cloud CLI.
- Una cuenta de Google Cloud con permisos para acceder a BigQuery.
- Power BI Desktop para visualizar el dashboard.

### 📥 2. Clonar el repositorio

Clonar el repositorio desde GitHub y acceder a la carpeta del proyecto:

```bash
git clone https://github.com/mvrtingonzalez/proyecto_4_logistica.git
cd proyecto_4_logistica
```

### 🐍 3. Crear los entornos virtuales e instalar dependencias

El proyecto utiliza tres entornos virtuales independientes para separar las dependencias de cada componente.

**Entorno principal: procesamiento y validación**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
deactivate
```

**Entorno de Airflow: orquestación**

```bash
python3 -m venv .venv-airflow
source .venv-airflow/bin/activate
pip install -r requirements-airflow.txt
deactivate
```

**Entorno de BigQuery y dbt: transformación**

```bash
python3 -m venv .venv-bigquery
source .venv-bigquery/bin/activate
pip install -r requirements-bigquery.txt
deactivate
```

### ☁️ 4. Configurar Google Cloud

Para permitir la conexión con Google BigQuery, es necesario instalar Google Cloud CLI y autenticarse con una cuenta que tenga los permisos correspondientes.

Iniciar sesión:

```bash
gcloud auth login --no-launch-browser
```

Configurar las credenciales de aplicación:

```bash
gcloud auth application-default login --no-launch-browser
```

Establecer el proyecto de Google Cloud:

```bash
gcloud config set project logistica-data-engineering
```

### 🔄 5. Configurar dbt

Crear el directorio de configuración de dbt si todavía no existe:

```bash
mkdir -p ~/.dbt
```

Configurar el archivo `profiles.yml` dentro de `~/.dbt/`, utilizando los siguientes parámetros de conexión:

- Perfil: `logistica`
- Tipo: `bigquery`
- Proyecto: `logistica-data-engineering`
- Dataset: `logistica_dw`
- Método de autenticación: `oauth`
- Ubicación: `US`

Activar el entorno de dbt y comprobar la conexión:

```bash
source .venv-bigquery/bin/activate

dbt debug --project-dir dbt_logistica_bigquery --profiles-dir ~/.dbt --profile logistica
```

### ⚙️ 6. Ejecutar el pipeline con Apache Airflow

Activar el entorno virtual de Airflow y configurar el directorio de trabajo:

```bash
source .venv-airflow/bin/activate

export AIRFLOW_HOME="$PWD/airflow_home"
```

Iniciar Airflow:

```bash
airflow standalone
```

Una vez iniciado, acceder a la interfaz web:

```text
http://localhost:8080
```

Desde la interfaz de Airflow, buscar el DAG `pipeline_logistica_bigquery` y ejecutarlo manualmente.

El pipeline realizará las siguientes tareas de manera secuencial:

1. Transformación de los datos.
2. Validación de calidad.
3. Carga de información en BigQuery.
4. Ejecución de modelos y pruebas dbt.

### 📊 7. Visualizar el dashboard

Para visualizar los resultados del proyecto, abrir el archivo `powerbi/dashboard_logistica.pbix` utilizando Power BI Desktop.

Si es necesario, configurar las credenciales de acceso a Google BigQuery para consultar los datos.

## 🎯 Conclusiones

El proyecto permitió desarrollar un pipeline de ingeniería de datos completo, integrando herramientas para la limpieza, validación, almacenamiento, transformación y visualización de información.

A través de Python, Great Expectations, BigQuery, dbt y Airflow se logró construir un flujo organizado y reproducible, finalizando con dashboards en Power BI para analizar la información logística.

Además, me permitió fortalecer mis conocimientos en Python, SQL y herramientas de ingeniería de datos, comprender cómo se integran en un entorno de trabajo real y adquirir experiencia práctica en el desarrollo de procesos ETL y análisis de información.