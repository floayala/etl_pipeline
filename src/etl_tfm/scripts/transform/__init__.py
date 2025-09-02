from .transform_weather import transform_weather
from .transform_exchange import transform_exchange
from .transform_crypto import transform_crypto

def transform_all():
    transform_weather()
    transform_exchange()
    transform_crypto()

