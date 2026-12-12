# Pipeline ETL: Pagos Bono al Trabajo de la Mujer (Chile)

Proyecto de ingenieria de datos construido por etapas sobre Ubuntu Server y PostgreSQL utilizando datos publicos del portal datos.gob.cl (SENCE).

## Etapa 1: Extraccion, limpieza y carga inicial (Completada)
- Extraccion: Descarga directa en Python desde URL publica del dataset de pagos a empleadores (BTM) por region.
- Transformacion (pandas): Normalizacion de nombres de columnas a snake_case, limpieza de espacios dobles, manejo de registros sin region asignada y preservacion de NULL para periodos previos a la creacion de la Region de Nuble.
- Carga (SQLAlchemy + psycopg): Ingesta en tabla pagos_btm_raw dentro de PostgreSQL con gestion de credenciales aisladas mediante .env.

## Etapa 2: Modelado Analitico y Calidad de Datos (Completada)
- Modelo Estrella (sql/modelo_estrella.sql): Normalizacion (unpivot) hacia dim_region (catalogo de regiones con codigo romano y nombre limpio) y fact_pagos_btm (montos anuales en CLP).
- Orquestacion y QA en Python (etl.py): Reconstruccion transaccional del modelo y pruebas automatizadas (assert) de cuadratura financiera entre la capa cruda y la tabla de hechos.

## Como ejecutarlo
1. Crear entorno virtual: python3 -m venv .venv && source .venv/bin/activate
2. Instalar dependencias: pip install -r requirements.txt
3. Copiar .env.example a .env y completar credenciales de PostgreSQL.
4. Ejecutar el pipeline completo: python etl.py
