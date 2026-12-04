value = int(input("Enter an integer: "))

if value < 2:
    print("This number is not prime.")

else:
    for divisor in range(2, value):
        if value % divisor == 0:
            print("This number is not prime.")
            break

    else:
        print("This number is prime!")
