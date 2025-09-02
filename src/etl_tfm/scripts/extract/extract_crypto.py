import pandas as pd
from datetime import datetime
from etl_tfm.utils.config import DATA_DIR, CRYPTO_URL
from etl_tfm.utils.http import session_with_retry


def extract_crypto():
    
    session = session_with_retry()
    response = session.get(url = CRYPTO_URL)
    if response.status_code != 200:
        raise Exception(f"ERROR in API: {response.status_code}")
    data = response.json()
    now = datetime.utcnow().isoformat()

    df = pd.DataFrame([
        {"crypto": "bitcoin", "price_eur": data["bitcoin"]["eur"], "timestamp": now},
        {"crypto": "ethereum", "price_eur": data["ethereum"]["eur"], "timestamp": now}
    ])

    output_path = DATA_DIR / "crypto_prices.csv"
    df.to_csv(output_path, index=False)
    print(f"Crypto prices saved: {output_path}")

if __name__ == "__main__":
    extract_crypto()
