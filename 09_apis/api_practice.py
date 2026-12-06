import requests

try:

    response = requests.get("https://jsonplaceholder.typicode.com/todos/1",
        timeout=10
    )

    response.raise_for_status()

    todo = response.json()

    print("Task ID:", todo["id"])
    print("Task title:", todo["title"])
    print("Completed:", todo["completed"])

except requests.exceptions.RequestException as error:
    print("Something went wrong:", error)