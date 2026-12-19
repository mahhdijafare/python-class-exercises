def is_prime(number):
    if number < 2:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


def filter_primes(numbers):
    prime_numbers = []

    for number in numbers:
        if is_prime(number):
            prime_numbers.append(number)

    return prime_numbers


numbers = [2, 5, 8, 11, 15, 17, 20, 23, 29]

result = filter_primes(numbers)

print("Prime numbers:", result)
