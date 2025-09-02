import logging
import pandas as pd
from etl_tfm.utils.config import DATA_DIR

def transform_weather():
    try:
        df = pd.read_csv(DATA_DIR / "weather.csv")
        logging.info("Transformando dataset meteorológico...")

        df["date"] = pd.to_datetime(df["date"], errors="coerce")

        output = DATA_DIR / "weather_transformed.csv"
        df.to_csv(output, index=False)
        logging.info(f"Weather transformado guardado en: {output}")
        return df
    except Exception as e:
        logging.error(f"Error transformando weather.csv: {e}")
        return None
