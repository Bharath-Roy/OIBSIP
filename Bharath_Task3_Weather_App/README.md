# Task 3: Weather App

A command-line weather application built with Python. It uses the free Open-Meteo geocoding and forecast APIs, so no API key is required.

## Features

- Search weather by city name.
- Shows current temperature, wind speed, humidity, and weather condition.
- Displays a short 3-day forecast.
- Handles invalid locations and network errors.

## How to Run

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Run the app:

```bash
python3 weather_app.py
```

## API Used

- Geocoding: `https://geocoding-api.open-meteo.com`
- Weather forecast: `https://api.open-meteo.com`
