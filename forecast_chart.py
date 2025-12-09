import matplotlib.pyplot as plt
from datetime import datetime
from weather_api import get_weather_emoji

def show_forecast_chart(data, city):
    timestamps = []
    temps = []
    hums = []
    descs = []

    for item in data["list"]:
        dt = datetime.fromtimestamp(item["dt"])
        timestamps.append(dt)
        temps.append(item["main"]["temp"])
        hums.append(item["main"]["humidity"])
        descs.append(item["weather"][0]["description"])

    plt.figure(figsize=(12, 5))
    plt.plot(timestamps, temps, label="Temperature (°C)", linewidth=2)
    plt.plot(timestamps, hums, label="Humidity (%)", linewidth=2)

    for i in range(0, len(timestamps), 6):
        emoji = get_weather_emoji(descs[i])
        plt.text(timestamps[i], temps[i], emoji, fontsize=12)

    plt.title(f"5-Day / 3-Hour Forecast for {city.title()}")
    plt.xlabel("Date & Time")
    plt.ylabel("Values")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
