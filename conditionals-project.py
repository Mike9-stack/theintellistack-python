
def main():
    password = input("Enter Your Password: ")

    if len(password) < 8:
        print("Too few characters!")

    elif not any(char in password for char in ["@", "#", "$", "%", "&", "?"]):
        print("Add special characters!")

    elif not any(char.isdigit() for char in password):
        print("Add numbers!")

    elif not any(char.isalpha() for char in password):
        print("Add letters!")

    else:
        print("Password Saved!")


main()
