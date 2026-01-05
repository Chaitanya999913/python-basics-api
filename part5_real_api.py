"""
Part 5: Real-World APIs - Weather & Crypto Dashboard
====================================================
Difficulty: Advanced
"""

import requests
import json
import os
from datetime import datetime


# ---------------- EXERCISE 1: ADD MORE CITIES ----------------
CITIES = {
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
    "bangalore": (12.9716, 77.5946),
    "chennai": (13.0827, 80.2707),
    "kolkata": (22.5726, 88.3639),
    "hyderabad": (17.3850, 78.4867),
    "new york": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
    "tokyo": (35.6762, 139.6503),
    "sydney": (-33.8688, 151.2093),
    "paris": (48.8566, 2.3522),
    "dubai": (25.2048, 55.2708),
    "singapore": (1.3521, 103.8198),
    "berlin": (52.5200, 13.4050),
}

CRYPTO_IDS = {
    "bitcoin": "btc-bitcoin",
    "ethereum": "eth-ethereum",
    "dogecoin": "doge-dogecoin",
    "cardano": "ada-cardano",
    "solana": "sol-solana",
    "ripple": "xrp-xrp",
}


# ---------------- WEATHER (OPEN-METEO + API KEY SUPPORT) ----------------
def get_weather(city_name):
    """Fetch weather using Open-Meteo (default) or OpenWeatherMap if API key exists."""

    city_lower = city_name.lower().strip()
    if city_lower not in CITIES:
        print("City not found.")
        return None

    lat, lon = CITIES[city_lower]

    api_key = os.environ.get("OPENWEATHER_API_KEY")

    # ---------------- EXERCISE 5: API KEY SUPPORT ----------------
    if api_key:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "lat": lat,
            "lon": lon,
            "appid": api_key,
            "units": "metric"
        }
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        data = r.json()

        return {
            "source": "openweather",
            "temp": data["main"]["temp"],
            "wind": data["wind"]["speed"],
            "condition": data["weather"][0]["description"]
        }

    # Open-Meteo fallback
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "timezone": "auto"
    }

    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    return r.json()


def display_weather(city):
    data = get_weather(city)
    if not data:
        return

    print("\n" + "=" * 40)
    print(f" Weather in {city.title()}")
    print("=" * 40)

    if isinstance(data, dict) and data.get("source") == "openweather":
        print(f" Temperature: {data['temp']}°C")
        print(f" Wind Speed: {data['wind']} m/s")
        print(f" Condition: {data['condition']}")
    else:
        w = data["current_weather"]
        print(f" Temperature: {w['temperature']}°C")
        print(f" Wind Speed: {w['windspeed']} km/h")
        print(f" Condition Code: {w['weathercode']}")

    save_results({"weather": data})


# ---------------- CRYPTO FUNCTIONS ----------------
def get_crypto_price(coin):
    coin_id = CRYPTO_IDS.get(coin.lower(), coin.lower())
    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return r.json()


def display_crypto(coin):
    data = get_crypto_price(coin)
    usd = data["quotes"]["USD"]

    print("\n" + "=" * 40)
    print(f" {data['name']} ({data['symbol']})")
    print("=" * 40)
    print(f" Price: ${usd['price']:,.2f}")
    print(f" 24h Change: {usd['percent_change_24h']:+.2f}%")

    save_results({"crypto": data})


# ---------------- EXERCISE 2: COMPARE MULTIPLE CRYPTOS ----------------
def compare_cryptos(coins):
    print("\n" + "=" * 60)
    print(" Crypto Price Comparison")
    print("=" * 60)
    print(f"{'Coin':<15}{'Price (USD)':<20}{'24h Change'}")

    results = []

    for coin in coins:
        data = get_crypto_price(coin)
        usd = data["quotes"]["USD"]
        print(f"{coin:<15}${usd['price']:<18,.2f}{usd['percent_change_24h']:+.2f}%")
        results.append({coin: usd})

    save_results({"compare": results})


# ---------------- EXERCISE 3: POST REQUEST EXAMPLE ----------------
def create_post():
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {"title": "My Post", "body": "Content"}

    r = requests.post(url, json=payload)
    r.raise_for_status()

    print("\nPost created successfully!")
    print(r.json())

    save_results({"post": r.json()})


# ---------------- EXERCISE 4: SAVE RESULTS TO FILE ----------------
def save_results(data):
    try:
        with open("results.json", "a") as f:
            json.dump(data, f, indent=2)
            f.write("\n")
    except Exception:
        pass


# ---------------- DASHBOARD ----------------
def dashboard():
    print("\n" + "=" * 50)
    print(" Real-World API Dashboard")
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 50)

    while True:
        print("""
1. Check Weather
2. Check Crypto Price
3. Compare Cryptos
4. Create POST Request
5. Quick Dashboard (Delhi + Bitcoin)
6. Exit
""")

        choice = input("Select: ").strip()

        if choice == "1":
            print(f"Available: {', '.join(CITIES.keys())}")
            display_weather(input("City: "))

        elif choice == "2":
            print(f"Available: {', '.join(CRYPTO_IDS.keys())}")
            display_crypto(input("Crypto: "))

        elif choice == "3":
            coins = input("Enter coins (comma separated): ").split(",")
            compare_cryptos([c.strip() for c in coins])

        elif choice == "4":
            create_post()

        elif choice == "5":
            display_weather("delhi")
            display_crypto("bitcoin")

        elif choice == "6":
            print("Goodbye 👋")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    dashboard()

# --- CHALLENGE EXERCISES ---
#
# Exercise 1: Add more cities to the CITIES dictionary
#             Find coordinates at: https://www.latlong.net/
#
# Exercise 2: Create a function that compares prices of multiple cryptos
#             Display them in a formatted table
#
# Exercise 3: Add POST request example
#             Use: https://jsonplaceholder.typicode.com/posts
#             Send: requests.post(url, json={"title": "My Post", "body": "Content"})
#
# Exercise 4: Save results to a JSON file
#             import json
#             with open("results.json", "w") as f:
#                 json.dump(data, f, indent=2)
#
# Exercise 5: Add API key support for OpenWeatherMap
#             Sign up at: https://openweathermap.org/api
#             Use environment variables:
#             import os
#             api_key = os.environ.get("OPENWEATHER_API_KEY")
