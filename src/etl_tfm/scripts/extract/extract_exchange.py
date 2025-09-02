import requests
import pandas as pd
from pathlib import Path
from datetime import datetime
from etl_tfm.utils.config import DATA_DIR, CITY, EXCHANGE_KEY, EXCHANGE_URL
from etl_tfm.utils.http import session_with_retry


def extract_exchange():
    api_key = EXCHANGE_KEY
    url = EXCHANGE_URL
    params = {
        "access_key": api_key,
        "base": "EUR",
        "symbols": "USD"
    }
    
    session = session_with_retry()
    response = session.get(url, params=params)
    if response.status_code != 200:
        raise Exception(f"ERROR in API: {response.status_code}")
    
    data = response.json()

    if not data.get("success") or "rates" not in data or "USD" not in data["rates"]:
        raise ValueError("Respuesta inesperada de la API:", data)

    fecha = data.get("date", datetime.utcnow().strftime('%Y-%m-%d'))
    rate = data["rates"]["USD"]

    df = pd.DataFrame([{
        "base_currency": "EUR",
        "target_currency": "USD",
        "rate": rate,
        "date": fecha
    }])

    output_path = DATA_DIR / "exchange.csv"
    df.to_csv(output_path, index=False)
    print(f"Exchange rate guardado en: {output_path}")

if __name__ == "__main__":
    extract_exchange()

