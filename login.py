usernames = []
passwords = []

while True:
    print("1. Register")
    print("2. Sign In")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        username = input("Create username: ")
        password = input("Create password: ")

        if username in usernames:
            print("Username already exist!")

        else:
            usernames.append(username)
            passwords.append(password)

            print("Registration successful!")

    elif choice == "2":
        username = input("Enter username: ")
        passwords = input("Enter password: ")

        if username in usernames:
            index = usernames.index(username) 
            if passwords[index == password]:
                print("Login successful!")

            else:
                print("Incorrect password!")
        else:
            print("Username not found!")

    elif choice == "3":
        print("Existing program...")
        break

    else:
        print("Invalid choice!")



       
