import json 
import matplotlib.pyplot as plt
import os
from datetime import datetime,timedelta
import requests 
import pandas as pd

today = datetime.now()
yesterday = today - timedelta(days=7)

start_day = yesterday.strftime("%Y-%m-%d")
end_day = today.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=41.01&longitude=28.98&start_date={start_day}&end_date={end_day}&daily=temperature_2m_max,temperature_2m_min&timezone=auto"

response = requests.get(url)
data = response.json()
print(data)

daily_data = data["daily"]

df = pd.DataFrame({
    "date": daily_data["time"],
    "temperature_2max": daily_data["temperature_2m_max"],
    "temperature_2min": daily_data["temperature_2m_min"]
})

df["date"] = pd.to_datetime(df["date"])

plt.figure(figsize=(10,6))
plt.plot(df["date"], df["temperature_2max"], marker = 'o', label = "Max Temperature")
plt.plot(df["date"], df["temperature_2min"], marker = 'o', label = "Min Temperature")

plt.xticks(rotation=45)
plt.title("Milan Status of the Weather -")
plt.legend()

plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.tight_layout()

plt.savefig("weather_chart.png")
plt.show()

if not os.path.exists("data"):
    os.makedirs("data")

file_path = "data/milan_weather.csv"
df.to_csv(file_path, index=True)
print(f"Data saved to {file_path}")

