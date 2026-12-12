import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

URL = "https://datos.gob.cl/dataset/e110cb4a-8e02-45d0-a6f0-3f82357b8c0c/resource/cfcfd102-c181-4259-9d0d-e176c35b50c7/download/1.-pagos-btm-2015-2018.csv"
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

df.to_sql("pagos_btm_raw", engine, if_exists="replace", index=False)
print("¡Carga completada con éxito!")
