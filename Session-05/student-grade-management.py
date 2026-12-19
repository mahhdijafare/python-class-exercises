students = {
    "Ali": {
        "Python": 18,
        "Database": 16,
        "Math": 19
    },

    "Sara": {
        "Python": 20,
        "Database": 18,
        "Math": 17
    },

    "Reza": {
        "Python": 15,
        "Database": 14,
        "Math": 16
    }
}

for name, grades in students.items():

    total = 0

    for subject, score in grades.items():
        total += score

    average = total / len(grades)

    print("Student:", name)

    for subject, score in grades.items():
        print(subject, ":", score)

    print("Average:", round(average, 2))
    print("--------------------")
