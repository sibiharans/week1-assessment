import csv


def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])
    return result


class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary

    def get_details(self):
        return f"{self.name}: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()}, team size: {self.team_size}"


def load_employees(path="employees.csv"):
    with open(path, newline="", encoding="utf-8") as f:
        return [
            {**row, "salary": int(row["salary"])}
            for row in csv.DictReader(f)
        ]


if __name__ == "__main__":
    employees = load_employees()

    # List comprehension: salary above 50000
    above_50k = [e["name"] for e in employees if e["salary"] > 50000]
    print("Above 50000:", above_50k)

    # filter + lambda: Chennai employees
    chennai = [e["name"] for e in filter(lambda e: e["city"] == "Chennai", employees)]
    print("Chennai:", chennai)

    # map + lambda (10% raise) and for loop with continue/break run silently
    raised = list(map(lambda e: e["salary"] * 1.1, employees))
    for s in [0] + [e["salary"] for e in employees]:
        if s == 0:
            continue
        if s > 85000:
            break

    # Custom exception with try/except/finally
    try:
        Employee("Test", -500)
    except InvalidSalaryError as err:
        print("Error:", err)
    finally:
        print("Transaction finished")