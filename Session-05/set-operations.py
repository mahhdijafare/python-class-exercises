event_a = {101, 102, 103, 104, 105}

event_b = {103, 104, 105, 106, 107}

common_students = event_a & event_b

all_students = event_a | event_b

print("Common Students:", common_students)

print("All Students:", all_students)

print("Number of Common Students:", len(common_students))

print("Total Students:", len(all_students))
