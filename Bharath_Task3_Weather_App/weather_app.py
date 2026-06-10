from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

import requests


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


@dataclass
class Location:
    name: str
    country: str
    latitude: float
    longitude: float
    timezone: str


def fetch_json(url: str, params: dict) -> dict:
    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    return response.json()


def find_location(query: str) -> Location | None:
    data = fetch_json(
        GEOCODING_URL,
        {
            "name": query,
            "count": 1,
            "language": "en",
            "format": "json",
        },
    )
    results = data.get("results") or []
    if not results:
        return None

    result = results[0]
    return Location(
        name=result["name"],
        country=result.get("country", "Unknown"),
        latitude=result["latitude"],
        longitude=result["longitude"],
        timezone=result.get("timezone", "auto"),
    )


def fetch_weather(location: Location) -> dict:
    return fetch_json(
        FORECAST_URL,
        {
            "latitude": location.latitude,
            "longitude": location.longitude,
            "timezone": location.timezone,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
            "daily": "weather_code,temperature_2m_max,temperature_2m_min",
            "forecast_days": 3,
        },
    )


def describe_weather(code: int) -> str:
    return WEATHER_CODES.get(code, f"Unknown weather code {code}")


def print_current_weather(location: Location, weather: dict) -> None:
    current = weather["current"]
    units = weather["current_units"]
    timestamp = datetime.fromisoformat(current["time"]).strftime("%d %b %Y, %I:%M %p")

    print("\nCurrent Weather")
    print("-" * 44)
    print(f"Location     : {location.name}, {location.country}")
    print(f"Updated      : {timestamp}")
    print(f"Condition    : {describe_weather(current['weather_code'])}")
    print(f"Temperature  : {current['temperature_2m']} {units['temperature_2m']}")
    print(f"Humidity     : {current['relative_humidity_2m']} {units['relative_humidity_2m']}")
    print(f"Wind Speed   : {current['wind_speed_10m']} {units['wind_speed_10m']}")


def print_forecast(weather: dict) -> None:
    daily = weather["daily"]
    units = weather["daily_units"]

    print("\n3-Day Forecast")
    print("-" * 44)
    for date, code, temp_min, temp_max in zip(
        daily["time"],
        daily["weather_code"],
        daily["temperature_2m_min"],
        daily["temperature_2m_max"],
    ):
        day = datetime.fromisoformat(date).strftime("%a, %d %b")
        print(
            f"{day:<13} {describe_weather(code):<24} "
            f"{temp_min:g}{units['temperature_2m_min']} - {temp_max:g}{units['temperature_2m_max']}"
        )


def main() -> None:
    print("Weather App")
    print("Enter a city name to get live weather details.")

    while True:
        city = input("\nCity name (or 'q' to quit): ").strip()
        if city.lower() in {"q", "quit", "exit"}:
            print("Goodbye.")
            return
        if not city:
            print("Please enter a city name.")
            continue

        try:
            location = find_location(city)
            if location is None:
                print("No matching city found. Try a more specific name.")
                continue

            weather = fetch_weather(location)
            print_current_weather(location, weather)
            print_forecast(weather)
        except requests.RequestException as exc:
            print(f"Network/API error: {exc}")
        except KeyError:
            print("Unexpected API response. Please try again later.")


if __name__ == "__main__":
    main()
