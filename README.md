# Pipeline ETL y Modelado Dimensional: Pagos BTM (Chile)

Pipeline de ingenieria de datos end-to-end sobre Linux que extrae registros publicos desde Datos Abiertos (datos.gob.cl), construye un esquema estrella en PostgreSQL, aplica transformaciones y pruebas con dbt Core, orquesta el flujo con Apache Airflow y expone indicadores en Power BI.

## Stack Tecnologico
* **Infraestructura:** Ubuntu Server, Bash, SSH, Git/GitHub
* **EL y Calidad:** Python 3.14, pandas, SQLAlchemy, psycopg
* **Base de Datos:** PostgreSQL (esquema estrella dim_region y fact_pagos_btm)
* **Transformacion:** dbt Core (dbt-postgres + dbt test)
* **Orquestacion:** Apache Airflow 3 (DAG pipeline_pagos_btm)
* **BI:** Power BI Desktop (DAX y dashboard_pagos_btm.pbix)

## Calidad de Datos y Ejecucion
1. Validacion financiera exacta entre tabla cruda y fact_pagos_btm ($4.651.022.973 CLP) sin montos negativos.
2. Tests declarativos en dbt (unique, not_null).

Ejecucion: python etl.py && cd transformacion_btm && dbt run && dbt test
