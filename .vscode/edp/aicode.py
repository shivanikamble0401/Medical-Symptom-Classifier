from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/weather", methods=["GET"])
def get_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 17.3850,
        "longitude": 78.4867,
        "current_weather": True
    }

    response = requests.get(url, params=params)
    return jsonify(response.json())

if __name__ == "__main__":
    app.run(debug=True)
