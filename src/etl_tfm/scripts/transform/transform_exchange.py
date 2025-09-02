import logging
import pandas as pd
from etl_tfm.utils.config import DATA_DIR

def transform_exchange():
    try:
        df = pd.read_csv(DATA_DIR / "exchange.csv")
        logging.info("Transformando dataset de tipos de cambio...")

        expected = {"base_currency", "target_currency", "rate", "date"}
        faltan = expected - set(df.columns)
        if faltan:
            raise ValueError(f"Faltan columnas en exchange.csv: {faltan}")

        df["date"] = pd.to_datetime(df["date"], errors="coerce")

        out = DATA_DIR / "exchange_transformed.csv"
        df.to_csv(out, index=False)
        logging.info(f"Exchange transformado guardado en: {out}")
        return df
    except Exception as e:
        logging.error(f"Error transformando exchange.csv: {e}")
        return None

