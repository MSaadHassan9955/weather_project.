Created By : Muhammad Saad Hassan

# Weather Dashboard (Streamlit)

An interactive weather web app that fetches real-time weather and 5-day forecast
data from the OpenWeatherMap API and visualizes it.

## Project Structure
```
weather_project/
├── api_client/
│   └── client.py        # OpenWeatherMap API calls
├── etl/
│   ├── extract.py        # Pulls the fields we need out of raw API JSON
│   └── transform.py      # Converts forecast list -> clean, sorted DataFrame
├── analysis/
│   └── plots.py          # All chart-building functions (matplotlib)
├── app.py                 # Streamlit UI — wires the above together
├── requirements.txt
└── README.md
```

## Features
- Enter any city name and fetch real-time current weather + 5-day/3-hour forecast.
- Displays: city, temperature, feels-like, condition, humidity, wind speed, weather icon.

### Charts
| Chart | Type |
|---|---|
| Temperature vs Feels-Like | Bar |
| Temperature Trend (forecast) | Line |
| Humidity vs Remaining Air | Donut |
| Wind Speed Comparison (daily avg) | Bar |
| 5-Day Temperature Forecast (min/avg/max) | Line + range band |

## Setup
1. Get a free API key from [openweathermap.org/api](https://openweathermap.org/api).
2. Create `.streamlit/secrets.toml`:
   ```toml
   OPENWEATHER_API_KEY = "your_api_key_here"
   ```
3. Install dependencies and run:
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Deployment
Push this folder to a GitHub repo and deploy on
[Streamlit Community Cloud](https://streamlit.io/cloud), setting `OPENWEATHER_API_KEY`
under the app's Secrets settings.
