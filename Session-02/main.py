salary = float(input("Enter your salary: "))

has_child = input("Do you have a child? (y/n): ") or "n"

tax_amount = 0

if salary > 10_000_000 and salary <= 25_000_000:
    tax_amount = (salary - 10_000_000) * 0.1

elif salary > 25_000_000:
    tax_amount = (15_000_000 * 0.1) + ((salary - 25_000_000) * 0.2)

if has_child == "y":
    tax_amount -= 500_000

final_salary = salary - tax_amount

print(f"Your final salary: {final_salary}")
