def calculate_salary(base_salary, **kwargs):
    family_allowance = 0

    if kwargs.get("is_married", False):
        family_allowance += 500000

    children = kwargs.get("children", 0)
    family_allowance += children * 200000

    net_salary = base_salary + family_allowance

    return net_salary


salary = calculate_salary(
    10000000,
    is_married=True,
    children=2
)

print("Final Salary:", salary)
