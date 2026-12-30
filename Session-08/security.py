try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
    print(f"Division result: {first_number / second_number}")

except ValueError:
    print("Error: Please enter a numeric value.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
