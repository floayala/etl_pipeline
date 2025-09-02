import logging
import pandas as pd
from psycopg2.extras import execute_values
from etl_tfm.utils.config import DATA_DIR
from etl_tfm.utils.db import get_connection

def load_weather():
    csv_path = DATA_DIR / "weather_transformed.csv"
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        logging.warning(f"No se encontró {csv_path}, omito carga de weather.")
        return
    if df.empty:
        logging.warning(f"{csv_path} está vacío, omito carga de weather.")
        return

    logging.info(f"Cargando {len(df)} filas en 'weather'...")
    create_sql = """
        CREATE TABLE IF NOT EXISTS weather (
            city TEXT,
            date TIMESTAMP,
            temperature DOUBLE PRECISION,
            humidity DOUBLE PRECISION,
            description TEXT
        );
    """
    cols = ["city", "date", "temperature", "humidity", "description"]
    rows = df[cols].values.tolist()
    insert_sql = f"INSERT INTO weather ({', '.join(cols)}) VALUES %s"

    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(create_sql)
        execute_values(cur, insert_sql, rows)
        conn.commit()
    logging.info("Carga de 'weather' completada")
