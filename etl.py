import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

URL = "https://datos.gob.cl/dataset/e110cb4a-8e02-45d0-a6f0-3f82357b8c0c/resource/cfcfd102-c181-4259-9d0d-e176c35b50c7/download/1.-pagos-btm-2015-2018.csv"

print("1. Extrayendo y limpiando datos crudos...")
df = pd.read_csv(URL, sep=",", thousands=".")
df.columns = ["region", "anio_2015", "anio_2016", "anio_2017", "anio_2018", "total_general"]
df["region"] = df["region"].replace("0", "Sin región")
df["region"] = df["region"].str.replace(r"\s+", " ", regex=True).str.strip()

load_dotenv()

url_db = (
    f"postgresql+psycopg://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)
engine = create_engine(url_db)

print("2. Cargando tabla cruda (pagos_btm_raw)...")
df.to_sql("pagos_btm_raw", engine, if_exists="replace", index=False)

print("3. Construyendo Modelo Estrella (dim_region y fact_pagos_btm)...")
with open("sql/modelo_estrella.sql", "r", encoding="utf-8") as f:
    sql_script = f.read()

with engine.begin() as conn:
    for statement in sql_script.split(";"):
        stmt = statement.strip()
        if stmt:
            conn.execute(text(stmt))

print("4. Ejecutando pruebas de calidad de datos...")
with engine.connect() as conn:
    total_raw = conn.execute(text("SELECT SUM(total_general) FROM pagos_btm_raw")).scalar()
    total_fact = conn.execute(text("SELECT SUM(monto_pagado) FROM fact_pagos_btm")).scalar()
    negativos = conn.execute(text("SELECT COUNT(*) FROM fact_pagos_btm WHERE monto_pagado < 0")).scalar()

assert total_raw == total_fact, f"Error de cuadratura: raw={total_raw}, fact={total_fact}"
assert negativos == 0, f"Se encontraron {negativos} montos negativos"

print(f"¡Pipeline completado con éxito! Total validado: ${total_fact:,.0f} CLP")
