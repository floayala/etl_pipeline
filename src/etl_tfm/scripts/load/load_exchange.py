import logging
import pandas as pd
from psycopg2.extras import execute_values
from etl_tfm.utils.config import DATA_DIR
from etl_tfm.utils.db import get_connection

def load_exchange():
    csv_path = DATA_DIR / "exchange_transformed.csv"
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        logging.warning(f"No se encontró {csv_path}, omito carga de exchange.")
        return
    if df.empty:
        logging.warning(f"{csv_path} está vacío, omito carga de exchange.")
        return

    logging.info(f"Cargando {len(df)} filas en 'exchange_rates'...")
    create_sql = """
        CREATE TABLE IF NOT EXISTS exchange_rates (
            base_currency TEXT,
            target_currency TEXT,
            rate DOUBLE PRECISION,
            date TIMESTAMP
        );
    """
    cols = ["base_currency", "target_currency", "rate", "date"]
    rows = df[cols].values.tolist()
    insert_sql = f"INSERT INTO exchange_rates ({', '.join(cols)}) VALUES %s"

    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(create_sql)
        execute_values(cur, insert_sql, rows)
        conn.commit()
    logging.info("Carga de 'exchange_rates' completada")
