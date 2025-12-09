import tkinter as tk
from tkinter import messagebox
from weather_api import get_current_weather, get_forecast, get_weather_emoji
from forecast_chart import show_forecast_chart

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Information Viewer")
        self.root.geometry("450x420")
        self.root.config(bg="#f0f4f7")

        title = tk.Label(root, text="🌤 Weather Information Viewer",
                         font=("Segoe UI", 18, "bold"), bg="#f0f4f7")
        title.pack(pady=15)

        container = tk.Frame(root, bg="#ffffff", bd=2, relief="groove")
        container.pack(pady=5, padx=20, fill="both", expand=True)

        tk.Label(container, text="City Name:", font=("Segoe UI", 12),
                 bg="#ffffff").pack(pady=(15, 3))

        self.city_entry = tk.Entry(container, font=("Segoe UI", 14),
                                   width=28, bd=2, relief="groove")
        self.city_entry.pack()

        btn_frame = tk.Frame(container, bg="#ffffff")
        btn_frame.pack(pady=15)

        tk.Button(btn_frame, text="Get Current Weather",
                  font=("Segoe UI", 11), width=17, bg="#4da6ff", fg="white",
                  relief="flat", command=self.get_weather).grid(row=0, column=0, padx=5)

        tk.Button(btn_frame, text="Show Forecast Chart",
                  font=("Segoe UI", 11), width=17, bg="#2ecc71", fg="white",
                  relief="flat", command=self.show_chart).grid(row=0, column=1, padx=5)

        self.output_label = tk.Label(container, text="", font=("Segoe UI", 12),
                                     bg="#ffffff", justify="left")
        self.output_label.pack(pady=5)

    def get_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showerror("Error", "Please enter a city!")
            return

        data = get_current_weather(city)

        if data["cod"] != 200:
            messagebox.showerror("Error", f"City not found: {city}")
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        desc = data["weather"][0]["description"]
        emoji = get_weather_emoji(desc)

        text = (
            f"{emoji} {desc.title()}\n\n"
            f"Temperature: {temp}°C\n"
            f"Humidity: {humidity}%\n"
            f"Pressure: {pressure} hPa\n"
        )
        self.output_label.config(text=text)

    def show_chart(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showerror("Error", "Please enter a city!")
            return

        data = get_forecast(city)

        if data["cod"] != "200":
            messagebox.showerror("Error", "City not found!")
            return

        show_forecast_chart(data, city)


root = tk.Tk()
app = WeatherApp(root)
root.mainloop()
