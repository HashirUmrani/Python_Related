# Importing required libraries
from flask import Flask, render_template, request  # For web app
import requests  # For making API requests

# Creating a Flask app instance
app = Flask(__name__)

# Defining the main route that handles GET and POST requests
@app.route('/', methods=['GET', 'POST'])
def main():
    # checking If the user submits the form (POST request)
    if request.method == 'POST':
        # Getting the city name entered by the user in the form
        city = request.form.get('data')

        # Defining the OpenWeatherMap API URL with the entered city and API key
        api_key = 'a400f7849a246356c9ea0008c4b6a4d1'
        api_url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}'

        # Sending a request to the API
        response = requests.get(api_url)

        # Checking if the city was found (status code 200 means OK)
        if response.status_code == 200:
            # Converting response JSON data to Python dictionary
            data = response.json()

            # Extracting useful weather info
            weather = data["weather"][0]["main"]
            temp_kelvin = data["main"]["temp"]
            temperature = round(temp_kelvin - 273.15, 2)  # Convert to Celsius
            wind_speed = data["wind"]["speed"]

            # Sending the weather data to the HTML page to show
            return render_template("index.html", city=city, weather=weather, temperature=temperature, wind_speed=wind_speed)
        else:
            # If city is not found, show an error message
            message = "City not found. Please try again."
            return render_template("index.html", message=message)

    # If it's a GET request (first time visiting page), just show the empty form
    return render_template("index.html")

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
