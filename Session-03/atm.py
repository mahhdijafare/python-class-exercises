account_balance = 1_000_000

while True:
    print("\n========== ATM SYSTEM ==========")
    print("1. View Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Close Account")
    print("================================")

    option = input("Select an option: ")

    if option == "1":
        print(f"Available balance: {account_balance} Toman")

    elif option == "2":
        money = int(input("Enter amount to withdraw: "))

        if money <= 0:
            print("Please enter a valid amount.")
        elif money > account_balance:
            print("Your account balance is insufficient.")
        else:
            account_balance -= money
            print("Your withdrawal has been completed.")
            print(f"Remaining balance: {account_balance} Toman")

    elif option == "3":
        money = int(input("Enter amount to deposit: "))

        if money <= 0:
            print("Please enter a valid amount.")
        else:
            account_balance += money
            print("Your deposit has been completed.")
            print(f"Updated balance: {account_balance} Toman")

    elif option == "4":
        print("Thank you for using our ATM!")
        break

    else:
        print("Invalid selection. Try again.")
