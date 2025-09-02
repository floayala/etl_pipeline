import logging
import pandas as pd
from psycopg2.extras import execute_values
from etl_tfm.utils.config import DATA_DIR
from etl_tfm.utils.db import get_connection

def load_crypto():
    csv_path = DATA_DIR / "crypto_transformed.csv"
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        logging.warning(f"No se encontró {csv_path}, omito carga de crypto.")
        return
    if df.empty:
        logging.warning(f"{csv_path} está vacío, omito carga de crypto.")
        return

    logging.info(f"Cargando {len(df)} filas en 'crypto_prices'...")
    create_sql = """
        CREATE TABLE IF NOT EXISTS crypto_prices (
            crypto TEXT,
            price_eur DOUBLE PRECISION,
            timestamp TIMESTAMP
        );
    """
    cols = ["crypto", "price_eur", "timestamp"]
    rows = df[cols].values.tolist()
    insert_sql = f"INSERT INTO crypto_prices ({', '.join(cols)}) VALUES %s"

    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(create_sql)
        execute_values(cur, insert_sql, rows)
        conn.commit()
    logging.info("Carga de 'crypto_prices' completada")
