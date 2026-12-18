from collections.abc import Callable
from dataclasses import dataclass

@dataclass(frozen=True)
class Weather:
    city: str
    temperature_c: float

class InvalidCity(ValueError):
    pass

class WeatherUnavailable(RuntimeError):
    pass

def lookup_city(raw: str, client: Callable[[str], Weather]) -> Weather:
    if not isinstance(raw, str):
        raise InvalidCity('Enter a city name.')
    city = raw.strip()
    if not city or len(city) > 100 or any(ord(c) < 32 or ord(c) == 127 for c in city):
        raise InvalidCity('Enter a valid city name.')
    try:
        return client(city)
    except (TimeoutError, ConnectionError):
        raise WeatherUnavailable('Weather temporarily unavailable.') from None
