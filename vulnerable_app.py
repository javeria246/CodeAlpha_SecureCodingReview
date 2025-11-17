# vulnerable_app.py

# Simple login system (vulnerable)
users = {"admin": "password123", "user1": "mypassword"}

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    # Vulnerable: hardcoded passwords, no hashing
    if username in users and users[username] == password:
        print("Login successful!")
    else:
        print("Login failed!")

def get_file():
    filename = input("Enter file name to read: ")
    
    # Vulnerable: no validation, can read any file
    with open(filename, "r") as f:
        print(f.read())

while True:
    choice = input("1) Login\n2) Read file\n3) Exit\nChoose: ")
    if choice == "1":
        login()
    elif choice == "2":
        get_file()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
