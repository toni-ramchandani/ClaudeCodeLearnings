# Offline weather contract

- Invalid city input must never invoke the injected client.
- Valid input is trimmed; reject empty, over-100-character and internal ASCII control-character inputs after trimming.
- TimeoutError and ConnectionError become a safe WeatherUnavailable message.
- Tests use injected offline clients, not a real API.
- Review gaps explicitly: exact length boundary, other exception types, client response validation, and real transport compatibility are not established by the supplied suite.
