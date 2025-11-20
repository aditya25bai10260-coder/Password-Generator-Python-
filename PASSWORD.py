import random

def generate_password():
    print("Welcome to the Password Generator!")

    
    length = int(input("Enter password length: "))

    
    print("Choose character types:")
    print("1 = Letters only")
    print("2 = Letters + Numbers")
    print("3 = Letters + Numbers + Symbols")

    choice = int(input("Enter choice (1/2/3): "))


    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    numbers = "0123456789"
    symbols = "!@#$%^&*?"

    
    if choice == 1:
        chars = letters
    elif choice == 2:
        chars = letters + numbers
    elif choice == 3:
        chars = letters + numbers + symbols
    else:
        print("Invalid choice!")
        return


    password = ""
    for i in range(length):
        password += random.choice(chars)

    print("Your password is:", password)


generate_password()
