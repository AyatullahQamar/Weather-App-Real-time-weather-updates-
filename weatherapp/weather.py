import requests

def get_weather(city_name):
    API_KEY = "bf0f51a6ca8362a1d9abba7f2c7aa180"  # Replace with your own API key
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    # Create request URL
    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': 'metric'  # 'metric' for °C, 'imperial' for °F
    }

    # Fetch data from API
    response = requests.get(BASE_URL, params=params)
    
    if response.status_code == 200:
        data = response.json()
    
       

        city = data['name']
        country = data['sys']['country']
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        weather_condition = data['weather'][0]['description'].capitalize()

        print(f"\n🌍 Weather in {city}, {country}:")
        print(f"🌡️ Temperature: {temperature}°C")
        print(f"💧 Humidity: {humidity}%")
        print(f"☁️ Condition: {weather_condition}\n")

    else:
        print("\n❌ City not found or API request failed.\n")


# --- Main program ---
if __name__ == "__main__":
    print("=== Real-Time Weather App ===")
    while True:
        city = input("Enter city name (or 'exit' to quit): ").strip()
        if city.lower() == 'exit':
            print("Goodbye! 👋")
            break
        get_weather(city)
