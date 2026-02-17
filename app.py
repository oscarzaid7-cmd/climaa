import requests
from flask import Flask, render_template, request
import os

app = Flask(__name__)
API_KEY = os.getenv("OPENWEATHER_API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None
    if request.method == "POST":
        city = request.form.get("city")
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=es"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            descripcion = data["weather"][0]["main"].lower()

            # Asignar imagen según el clima
            imagen = "default.png"
            if "clear" in descripcion:
                imagen = "soleado.png"
            elif "cloud" in descripcion:
                imagen = "nublado.png"
            elif "rain" in descripcion or "drizzle" in descripcion:
                imagen = "lluvia.png"
            elif "snow" in descripcion:
                imagen = "nieve.png"

            weather = {
                "ciudad": data["name"],
                "pais": data["sys"]["country"],
                "temperatura": data["main"]["temp"],
                "descripcion": data["weather"][0]["description"],
                "icono": data["weather"][0]["icon"],
                "humedad": data["main"]["humidity"],
                "viento": data["wind"]["speed"],
                "presion": data["main"]["pressure"],
                "imagen": imagen
            }
        else:
            error = "Ciudad no encontrada"
    return render_template("index.html", weather=weather, error=error)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
