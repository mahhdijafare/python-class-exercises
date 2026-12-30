def find_average(numbers):
    if not numbers:
        raise ValueError("No numbers were provided.")

    total = sum(numbers)
    count = len(numbers)

    return total / count


student_scores = []

try:
    average = find_average(student_scores)
    print("Average score:", average)

except ValueError as error:
    print("Custom Error:", error)
