import random

while True:
    print("\n========== GAME CENTER ==========")
    print("1. Create Password")
    print("2. Guess the Secret Number")
    print("3. Close Program")

    option = input("Select an option: ")

    if option == "1":
        password_length = int(input("How many characters do you need? "))

        if password_length <= 0:
            print("Please enter a valid password length.")
        else:
            symbols = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*!"
            generated_password = ""

            for count in range(password_length):
                generated_password += random.choice(symbols)

            print(f"Generated password: {generated_password}")

    elif option == "2":
        target_number = random.randint(1, 100)
        attempts = 7

        print("\nFind the hidden number between 1 and 100!")

        for count in range(attempts):
            print(f"Remaining attempts: {attempts}")
            user_guess = int(input("Enter your number: "))

            if user_guess == target_number:
                print("Congratulations! You guessed correctly.")
                break

            elif user_guess < target_number:
                print("Your guess is too small!")

            else:
                print("Your guess is too large!")

            attempts -= 1

        else:
            print("Game over! Better luck next time.")
            print(f"The correct number was: {target_number}")

    elif option == "3":
        print("Thanks for playing!")
        break

    else:
        print("Invalid choice. Please select again.")
