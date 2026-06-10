def test_describe_weather_known_code(load_module):
    weather_app = load_module("weather_app", "Bharath_Task3_Weather_App/weather_app.py")

    assert weather_app.describe_weather(0) == "Clear sky"


def test_describe_weather_unknown_code(load_module):
    weather_app = load_module("weather_app", "Bharath_Task3_Weather_App/weather_app.py")

    assert weather_app.describe_weather(999) == "Unknown weather code 999"
