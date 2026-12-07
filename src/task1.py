# Block A: Bonus function with *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    total = (salary * rate) + sum(extras)
    if "cap" in options and total > options["cap"]:
        return options["cap"]
    return total


# Block B: Custom Exception and OOP Classes
class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Monthly Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Monthly Salary: {self.salary}, Team Size: {self.team_size}"


# Block C: Comprehensions, map, lambda, and filter
employees = [
    {"id": 1, "name": "Arun", "department": "Sales", "salary": 30000, "city": "Chennai"},
    {"id": 2, "name": "Priya", "department": "HR", "salary": 45000, "city": "Chennai"},
    {"id": 3, "name": "Rahul", "department": "IT", "salary": 60000, "city": "Bangalore"},
    {"id": 4, "name": "Divya", "department": "IT", "salary": 75000, "city": "Chennai"},
    {"id": 5, "name": "Karthik", "department": "Finance", "salary": 90000, "city": "Mumbai"},
    {"id": 6, "name": "Meena", "department": "Sales", "salary": 52000, "city": "Bangalore"},
    {"id": 7, "name": "Suresh", "department": "IT", "salary": 68000, "city": "Chennai"},
    {"id": 8, "name": "Anitha", "department": "HR", "salary": 48000, "city": "Mumbai"},
]

above_50k = [emp["name"] for emp in employees if emp["salary"] > 50000]
print(f"Above 50000: {above_50k}")

raised_salaries = list(map(lambda emp: round(emp["salary"] * 1.10, 2), employees))

chennai_emps = [emp["name"] for emp in filter(lambda emp: emp["city"] == "Chennai", employees)]
print(f"Chennai: {chennai_emps}")


# Block D: Loops (continue/break) and Exception Handling
sample_salaries = [30000, 0, 45000, 60000, 90000, 52000]
for sal in sample_salaries:
    if sal == 0:
        continue
    if sal > 85000:
        break

try:
    invalid_emp = Employee("TestUser", -500)
except InvalidSalaryError as e:
    print(f"Error: {e}")
finally:
    print("Transaction finished")
