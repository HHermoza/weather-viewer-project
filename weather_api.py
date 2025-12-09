import requests

API_KEY = "967d64065244fe339e048222a1e623fe"

def get_weather_emoji(desc):
    desc = desc.lower()
    if "clear" in desc: return "☀️"
    if "cloud" in desc: return "☁️"
    if "rain"  in desc: return "🌧️"
    if "storm" in desc: return "⛈️"
    if "snow"  in desc: return "❄️"
    if "mist"  in desc or "fog" in desc: return "🌫️"
    return "🌍"

def get_current_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    return response.json()

def get_forecast(city):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    return response.json()
