from .load_weather import load_weather
from .load_exchange import load_exchange
from .load_crypto import load_crypto

def load_all():
    load_weather()
    load_exchange()
    load_crypto()
