for num in range(1, 51):

    if num == 42:
        break

    if num % 5 == 0:
        continue

    if num % 3 == 0:
        print(num)
