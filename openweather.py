# etl_pipeline_demo
# A simple Python ETL pipeline demo using a public API (OpenWeather)
# Shows Bronze/Silver/Gold medallion structure, logging, and transformations


import os
import requests
import pandas as pd
from datetime import datetime


#--------
# CONFIG
#--------

API_KEY = "demo" # Replace with your own OpenWeather API key if running live
CITY = "Calgary,CA"
RAW_PATH = "data/bronze/weather_raw.json"
CLEAN_PATH = "data/silver/weather_clean.parquet"
AGG_PATH = "data/gold/weather_summary.csv"


os.makedirs("data/bronze", exist_ok=True)
os.makedirs("data/silver", exist_ok=True)
os.makedirs("data/gold", exist_ok=True)


# --------------------
# EXTRACT (Bronze)
# --------------------

def extract_weather():
url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
response = requests.get(url)
if response.status_code != 200:
raise Exception(f"API request failed: {response.status_code}")
data = response.json()
with open(RAW_PATH, "w") as f:
f.write(response.text)
print(f"[EXTRACT] Raw data saved to {RAW_PATH}")
return data


# -----------------------------
# TRANSFORM (Silver)
# -----------------------------

def transform_weather(raw):
# Flatten JSON into tabular format
record = {
"city": raw["name"],
"temp_c": raw["main"]["temp"],
"humidity": raw["main"]["humidity"],
"pressure": raw["main"]["pressure"],
"weather": raw["weather"][0]["description"],
"wind_speed": raw["wind"]["speed"],
"timestamp": datetime.utcfromtimestamp(raw["dt"])
}
df = pd.DataFrame([record])
df.to_parquet(CLEAN_PATH, index=False)
print(f"[TRANSFORM] Clean data saved to {CLEAN_PATH}")
return df


# --------------
# LOAD (Gold)
# --------------

def load_summary(df):
# Example aggregation: summarize weather metrics by day
df["date"] = df["timestamp"].dt.date
summary = df.groupby("date").agg(
avg_temp=("temp_c", "mean"),
avg_humidity=("humidity", "mean"),
avg_wind=("wind_speed", "mean")
).reset_index()
summary.to_csv(AGG_PATH, index=False)
print(f"[LOAD] Aggregated summary saved to {AGG_PATH}")
return summary


# -----------------------------
# MAIN
# --------

if __name__ == "__main__":
raw = extract_weather()
clean_df = transform_weather(raw)
print("ETL pipeline completed successfully!")
