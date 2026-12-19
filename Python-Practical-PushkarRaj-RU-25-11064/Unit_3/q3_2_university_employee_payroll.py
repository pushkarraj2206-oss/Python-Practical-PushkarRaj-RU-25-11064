# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 3 | Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        return (f"{self.emp_id:<8}{self.name:<20}{self.department:<16}"
                f"{self.role():<12}{self.calculate_salary():>14,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_percent, da_percent, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = base_salary * hra_percent / 100
        self.da = base_salary * da_percent / 100
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_percent = attendance_percent

    def calculate_salary(self):
        return self.base_salary * self.attendance_percent / 100

    def role(self):
        return "Intern"


employees = [
    FullTimeEmployee("E101", "Dr. Anita Sharma", "Computer Sc.", 85000, 20, 12, 10000),
    FullTimeEmployee("E102", "Prof. Rahul Verma", "Mathematics", 72000, 20, 12, 7500),
    FullTimeEmployee("E103", "Meera Nair", "Administration", 45000, 15, 10, 3000),
    PartTimeEmployee("E201", "Karan Patel", "Physics", 800, 62),
    PartTimeEmployee("E202", "Sneha Iyer", "English", 650, 48),
    Intern("E301", "Aman Gupta", "Computer Sc.", 12000, 92),
    Intern("E302", "Riya Das", "Library", 10000, 85),
]

print("=" * 80)
print("                 MONTHLY PAYROLL REPORT - UNIVERSITY")
print("=" * 80)
print(f"{'ID':<8}{'Name':<20}{'Department':<16}{'Type':<12}{'Salary (Rs.)':>14}")
print("-" * 80)

total_expenditure = 0
for employee in employees:
    print(employee.display_info())
    total_expenditure += employee.calculate_salary()

print("-" * 80)
print(f"{'TOTAL MONTHLY EXPENDITURE':<56}{total_expenditure:>24,.2f}")
print("=" * 80)

by_type = {}
for employee in employees:
    by_type[employee.role()] = by_type.get(employee.role(), 0) + employee.calculate_salary()
print("\nExpenditure by employee type")
for kind, amount in by_type.items():
    print(f"  {kind:<12}: Rs. {amount:>12,.2f}")
