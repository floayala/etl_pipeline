import pandas as pd
from datetime import datetime
from etl_tfm.utils.http import session_with_retry
from etl_tfm.utils.config import DATA_DIR, CITY, OW_KEY, OW_URL


def extract_weather():
    """Extrae datos meteorológicos de la API de OpenWeather y los guarda como CSV."""

    url = OW_URL
    params = {"q": CITY, "appid": OW_KEY, "units": "metric", "lang": "es"}

    session = session_with_retry()
    response = session.get(url, params=params)
    
    if response.status_code != 200:
        raise Exception(f"ERROR in API: {response.status_code}")

    data = response.json()

    df = pd.DataFrame([{
        "city": "Madrid",
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"]
    }])
    path = DATA_DIR / "weather.csv"
    df.to_csv(path, index=False)
    return df
if __name__ == "__main__":
    extract_weather()