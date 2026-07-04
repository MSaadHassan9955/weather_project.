import streamlit as st

from api_client.client import fetch_current_weather, fetch_forecast_weather
from etl.extract import extract_current_weather, extract_forecast_weather
from etl.transform import transform_forecast_weather
from analysis.plots import (
    plot_temp_vs_feels_like,
    plot_temperature_trend,
    plot_humidity_donut,
    plot_wind_speed_comparison,
    plot_5day_forecast,
)

st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌦",
    layout="wide",
)

# ================= CSS =================
st.markdown("""
<style>
.main { padding: 1rem; font-family: 'Arial', sans-serif; }

.header {
    background: linear-gradient(90deg, #141E30, #243B55);
    padding: 20px;
    border-radius: 12px;
    color: white;
    text-align: center;
    font-size: 32px;
    font-weight: 700;
    margin-bottom: 20px;
}

.stTextInput>div>div>input { border-radius: 8px; padding: 8px; font-size: 14px; }

.stButton>button {
    background: linear-gradient(90deg, #1CB5E0, #000851);
    color: white;
    font-size: 14px;
    font-weight: bold;
    padding: 6px 20px;
    border-radius: 8px;
    border: none;
    margin-top: 5px;
}
.stButton>button:hover { background: linear-gradient(90deg, #000851, #1CB5E0); }

.card {
    background-color: white;
    padding: 12px 10px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
    margin-bottom: 8px;
}
.card h3 { margin-bottom: 3px; font-size: 16px; color: #555; }
.card p { font-size: 22px; font-weight: 600; color: #111; }

.section-title {
    font-size: 22px;
    font-weight: 600;
    margin-top: 20px;
    margin-bottom: 8px;
    color: #111;
}
</style>
""", unsafe_allow_html=True)

# ================= HEADER =================
st.markdown('<div class="header">🌦 Weather Dashboard</div>', unsafe_allow_html=True)

# ================= INPUT =================
city = st.text_input("Enter City Name", placeholder="e.g. Karachi, Lahore, London")
search_btn = st.button("🔍 Get Weather")

# ================= MAIN LOGIC =================
if search_btn and city:
    with st.spinner("Fetching weather data..."):
        raw_current = fetch_current_weather(city)
        raw_forecast = fetch_forecast_weather(city)

    if raw_current.get("cod") != 200:
        st.error("❌ City not found. Enter a valid city.")
    else:
        # -------- ETL: extract + transform --------
        current = extract_current_weather(raw_current)
        forecast_list = extract_forecast_weather(raw_forecast)
        forecast_df = transform_forecast_weather(forecast_list)

        # -------- Metric Cards --------
        cols = st.columns(4)
        metrics = [
            ("🌡 Temperature", f"{current['temperature']} °C"),
            ("🤒 Feels Like", f"{current['feels_like']} °C"),
            ("💧 Humidity", f"{current['humidity']} %"),
            ("🌬 Wind", f"{current['windspeed']} m/s"),
        ]
        for col, (title, value) in zip(cols, metrics):
            col.markdown(f"""
            <div class="card"><h3>{title}</h3><p>{value}</p></div>
            """, unsafe_allow_html=True)

        # -------- Condition + Icon --------
        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2 = st.columns([1, 3])
        with c1:
            st.image(f"https://openweathermap.org/img/wn/{current['icon']}@2x.png")
        with c2:
            st.markdown(f"""
            <div class="card"><h3>🌤 Condition</h3><p>{current['condition']}</p></div>
            """, unsafe_allow_html=True)

        # ================= VISUALIZATIONS =================
        st.markdown('<div class="section-title">📊 Weather Analysis</div>', unsafe_allow_html=True)

        row1_col1, row1_col2 = st.columns([1, 1])
        with row1_col1:
            st.pyplot(plot_temp_vs_feels_like(current))
        with row1_col2:
            st.pyplot(plot_humidity_donut(current["humidity"]))

        st.pyplot(plot_temperature_trend(forecast_df), use_container_width=True)
        st.pyplot(plot_wind_speed_comparison(forecast_df), use_container_width=True)
        st.pyplot(plot_5day_forecast(forecast_df), use_container_width=True)
