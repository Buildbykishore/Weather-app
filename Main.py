
import requests
import os

API_KEY = os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):

    if not API_KEY:
        print("API key not found!")
        print("Please configure OPENWEATHER_API_KEY.")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            print("City not found! Please check the city name.")
            return

        if response.status_code == 401:
            print("Invalid API key or API key not activated.")
            return

        response.raise_for_status()

        data = response.json()

        # Extract weather information
        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        # Display weather report
        print("\n========== WEATHER REPORT ==========")

        print("City:", city_name)
        print("Country:", country)
        print("Temperature:", temperature, "°C")
        print("Feels Like:", feels_like, "°C")
        print("Humidity:", humidity, "%")
        print("Weather:", weather.title())
        print("Wind Speed:", wind_speed, "m/s")

        print("====================================")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")

    except requests.exceptions.RequestException as error:
        print("Network error:", error)

    except (KeyError, ValueError):
        print("Unable to process weather data.")


# Main program
while True:

    print("\n==============================")
    print("       WEATHER APPLICATION")
    print("==============================")

    print("1. Check Weather")
    print("2. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        city = input("Enter city name: ").strip()

        if city:
            get_weather(city)
        else:
            print("City name cannot be empty.")

    elif choice == "2":

        print("Thank you for using Weather App!")
        break

    else:
        print("Invalid choice! Select 1 or 2.")
      
