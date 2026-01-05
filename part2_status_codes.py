import requests

print("=== PART 2: EXERCISES ===")

# Exercise 1: Fetch user with ID 5 and print phone

print("\n--- Exercise 1: User 5 Phone Number ---")

url_user5 = "https://jsonplaceholder.typicode.com/users/5"
response_user5 = requests.get(url_user5)

if response_user5.status_code == 200:
    user5 = response_user5.json()
    print("Name:", user5["name"])
    print("Phone:", user5["phone"])
else:
    print("User not found!")



# Exercise 2: Check status code before printing data

print("\n--- Exercise 2: Status Code Check ---")

url_invalid = "https://jsonplaceholder.typicode.com/users/50"
response_invalid = requests.get(url_invalid)

if response_invalid.status_code == 200:
    print(response_invalid.json())
else:
    print("Resource not found!")



# Exercise 3: Count comments on post ID 1

print("\n--- Exercise 3: Count Comments ---")

url_comments = "https://jsonplaceholder.typicode.com/posts/1/comments"
response_comments = requests.get(url_comments)

if response_comments.status_code == 200:
    comments = response_comments.json()
    print("Total comments on post 1:", len(comments))
else:
    print("Comments not found!")


# --- EXERCISES ---
#
# Exercise 1: Fetch user with ID 5 and print their phone number
#             URL: https://jsonplaceholder.typicode.com/users/5
#
# Exercise 2: Check if a resource exists before printing data
#             if response.status_code == 200:
#                 print(data)
#             else:
#                 print("Resource not found!")
#
# Exercise 3: Count how many comments are on post ID 1
#             URL: https://jsonplaceholder.typicode.com/posts/1/comments
