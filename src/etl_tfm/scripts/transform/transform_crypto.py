import logging
import pandas as pd
from etl_tfm.utils.config import DATA_DIR

def transform_crypto():
    try:
        df = pd.read_csv(DATA_DIR / "crypto_prices.csv")
        logging.info("Transformando dataset de criptomonedas...")

        expected = {"crypto", "price_eur", "timestamp"}
        faltan = expected - set(df.columns)
        if faltan:
            raise ValueError(f"Faltan columnas en crypto.csv: {faltan}")

        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

        out = DATA_DIR / "crypto_transformed.csv"
        df.to_csv(out, index=False)
        logging.info(f"Crypto transformado guardado en: {out}")
        return df
    except Exception as e:
        logging.error(f"Error transformando crypto.csv: {e}")
        return None

