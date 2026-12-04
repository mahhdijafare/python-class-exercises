num = int(input("Please enter a number: "))

factorial = 1

if num < 0:
    print("Negative numbers are not allowed.")
else:
    for count in range(1, num + 1):
        factorial *= count

    print(f"The factorial result is: {factorial}")
