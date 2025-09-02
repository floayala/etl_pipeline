from .extract_weather import extract_weather
from .extract_exchange import extract_exchange
from .extract_crypto import extract_crypto

def extract_all():
    extract_weather()
    extract_exchange()
    extract_crypto()
