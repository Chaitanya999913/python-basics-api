import requests

OMDB_API_KEY = "your_api_key_here"  # Replace with your OMDb API key


def get_user_info():
    """Fetch user info based on user input."""
    print("=== User Information Lookup ===\n")
    user_id = input("Enter user ID (1-10): ")

    if not user_id.isdigit():
        print("Invalid user ID! Must be a number.")
        return

    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(f"\n--- User #{user_id} Info ---")
        print(f"Name: {data['name']}")
        print(f"Email: {data['email']}")
        print(f"Phone: {data['phone']}")
        print(f"Website: {data['website']}")
    else:
        print(f"\nUser with ID {user_id} not found!")


def search_posts():
    """Search posts by user ID and optionally show comments."""
    print("\n=== Post Search ===\n")
    user_id = input("Enter user ID to see their posts (1-10): ")

    if not user_id.isdigit():
        print("Invalid user ID! Must be a number.")
        return

    url = "https://jsonplaceholder.typicode.com/posts"
    params = {"userId": user_id}
    response = requests.get(url, params=params)
    posts = response.json()

    if not posts:
        print("No posts found for this user.")
        return

    print(f"\n--- Posts by User #{user_id} ---")
    for i, post in enumerate(posts, 1):
        print(f"{i}. {post['title']}")

    # Ask if user wants to see comments for a post
    choice = input("\nDo you want to see comments for a post? (y/n): ").lower()
    if choice == "y":
        post_number = input(f"Enter post number (1-{len(posts)}): ")
        if post_number.isdigit() and 1 <= int(post_number) <= len(posts):
            post_id = posts[int(post_number) - 1]['id']
            show_comments(post_id)
        else:
            print("Invalid post number.")


def show_comments(post_id):
    """Fetch and display comments for a post."""
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}/comments"
    response = requests.get(url)
    comments = response.json()
    print(f"\n--- Comments for Post #{post_id} ---")
    for c in comments:
        print(f"{c['name']} ({c['email']}): {c['body']}\n")


def search_todos():
    """Search todos by completion status."""
    print("\n=== Todo Search ===\n")
    status = input("Completed? (true/false): ").lower()

    if status not in ["true", "false"]:
        print("Invalid input! Enter true or false.")
        return

    url = "https://jsonplaceholder.typicode.com/todos"
    params = {"completed": status}
    response = requests.get(url, params=params)
    todos = response.json()

    print(f"\nFound {len(todos)} todos:")
    for todo in todos[:5]:
        print("-", todo["title"])


def get_crypto_price():
    """Fetch cryptocurrency price."""
    print("\n=== Cryptocurrency Price Checker ===\n")
    print("Available coins: btc-bitcoin, eth-ethereum, doge-dogecoin")
    coin_id = input("Enter coin ID: ").lower().strip()
    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        usd = data['quotes']['USD']
        print(f"\n--- {data['name']} ({data['symbol']}) ---")
        print(f"Price: ${usd['price']:,.2f}")
        print(f"24h Change: {usd['percent_change_24h']:+.2f}%")
    else:
        print(f"\nCoin '{coin_id}' not found!")


def get_weather():
    """Fetch weather for supported cities."""
    print("\n=== Weather Checker ===\n")
    cities = {"delhi": (28.61, 77.23), "mumbai": (19.07, 72.87), "pune": (18.52, 73.85)}
    city = input("Enter city: ").lower()
    if city not in cities:
        print("City not supported.")
        return

    lat, lon = cities[city]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    response = requests.get(url)
    weather = response.json()["current_weather"]
    print(f"\nWeather in {city.title()}")
    print("Temperature:", weather["temperature"], "°C")
    print("Wind Speed:", weather["windspeed"], "km/h")


# ------------------ OMDb API ------------------
def search_movies():
    """Fetch movie info using OMDb API."""
    if OMDB_API_KEY == "your_api_key_here":
        print("\nPlease set your OMDb API key first!")
        return

    query = input("Enter movie title to search: ")
    url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&t={query}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data.get("Response") == "True":
            print(f"\nTitle: {data['Title']}")
            print(f"Year: {data['Year']}")
            print(f"Genre: {data['Genre']}")
            print(f"Director: {data['Director']}")
            print(f"IMDB Rating: {data['imdbRating']}")
            print(f"Plot: {data['Plot']}")
        else:
            print("Movie not found!")
    else:
        print("Error fetching movie data.")


def main():
    """Main menu for the program."""
    while True:
        print("\nChoose an option:")
        print("1. Look up user info")
        print("2. Search posts by user")
        print("3. Check crypto price")
        print("4. Weather")
        print("5. Search todos")
        print("6. Search movies (OMDb API)")
        print("7. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            get_user_info()
        elif choice == "2":
            search_posts()
        elif choice == "3":
            get_crypto_price()
        elif choice == "4":
            get_weather()
        elif choice == "5":
            search_todos()
        elif choice == "6":
            search_movies()
        elif choice == "7":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()


# --- EXERCISES ---
#
# Exercise 1: Add a function to fetch weather for a city
#             Use Open-Meteo API (no key required):
#             https://api.open-meteo.com/v1/forecast?latitude=28.61&longitude=77.23&current_weather=true
#             Challenge: Let user input city name (you'll need to find lat/long)
#
# Exercise 2: Add a function to search todos by completion status
#             URL: https://jsonplaceholder.typicode.com/todos
#             Params: completed=true or completed=false
#
# Exercise 3: Add input validation (check if user_id is a number)
