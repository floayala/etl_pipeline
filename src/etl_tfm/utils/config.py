import os
from pathlib import Path

# Carpeta de datos (la monta Docker en /opt/airflow/data)
DATA_DIR = Path(os.environ.get("DATA_DIR", "./etl_tfm/data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Parámetros de negocio
CITY = os.environ.get("CITY", "Madrid")

# API Keys
OW_KEY = os.environ.get("OPENWEATHER_API_KEY", "XXXXXXXXXXXXXXXXXXXXXXXXXXX")
EXCHANGE_KEY = os.environ.get("EXCHANGE_API_KEY", "XXXXXXXXXXXXXXXXXXXXXXXXXXX")

# Endpoints (sobre-escribibles por variables de entorno)
OW_URL = os.environ.get("OPENWEATHER_URL", "https://api.openweathermap.org/data/2.5/weather")
CRYPTO_URL = os.environ.get("CRYPTO_URL", "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=eur")
EXCHANGE_URL = os.environ.get("EXCHANGE_URL", "https://api.exchangeratesapi.io/v1/latest")


