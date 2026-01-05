import requests

print("=== EXERCISE 1: Fetch Post 5 ===")
url1 = "https://jsonplaceholder.typicode.com/posts/5"
res1 = requests.get(url1)
print("Status Code:", res1.status_code)
print(res1.json())

print("\n=== EXERCISE 2: Fetch All Users ===")
url2 = "https://jsonplaceholder.typicode.com/users"
res2 = requests.get(url2)
print("Status Code:", res2.status_code)
print(res2.json())

print("\n=== EXERCISE 3: Fetch Non-Existing Post ===")
url3 = "https://jsonplaceholder.typicode.com/posts/999"
res3 = requests.get(url3)
print("Status Code:", res3.status_code)
print(res3.json())
