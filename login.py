# Simple Login System

USERNAME = "admin"
PASSWORD = "12345"

attempts = 3

while attempts > 0:
    print("\n===== Login System =====")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == USERNAME and password == PASSWORD:
        print("\nLogin Successful!")
        print("Welcome,", username)
        break
    else:
        attempts -= 1
        print("\nInvalid Username or Password.")
        print("Attempts Left:", attempts)

if attempts == 0:
    print("\nAccount Locked!")