import unittest
from unittest.mock import Mock
from weather_service import Weather, InvalidCity, WeatherUnavailable, lookup_city

class WeatherTests(unittest.TestCase):
    def test_invalid_never_calls_client(self):
        for raw in ('', '  ', None, 'x'*101, 'New\nYork', 'A\x7fB'):
            with self.subTest(raw=raw):
                client = Mock()
                with self.assertRaises(InvalidCity):
                    lookup_city(raw, client)
                client.assert_not_called()

    def test_valid_calls_once(self):
        for raw, expected in [(' New York ', 'New York'), ('Pune', 'Pune'), ('São Paulo', 'São Paulo')]:
            with self.subTest(raw=raw):
                result = Weather(expected, 24.0)
                client = Mock(return_value=result)
                self.assertEqual(lookup_city(raw, client), result)
                client.assert_called_once_with(expected)

    def test_transport_error(self):
        for error in (TimeoutError('synthetic internal detail'), ConnectionError('synthetic internal detail')):
            with self.subTest(error=error):
                client = Mock(side_effect=error)
                with self.assertRaisesRegex(WeatherUnavailable, '^Weather temporarily unavailable\\.$'):
                    lookup_city('Pune', client)
                client.assert_called_once_with('Pune')
