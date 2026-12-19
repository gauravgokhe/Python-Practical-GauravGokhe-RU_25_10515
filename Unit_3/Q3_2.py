# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 3
# Question Number: 3.2
# University Employee & Payroll System
# Create a base class Employee with attributes (emp_id,
# name, department, base_salary) and methods
# calculate_salary() and display_info(). Derive
# three subclasses: FullTimeEmployee (adds HRA, DA,
# bonus), PartTimeEmployee (hourly rate × hours worked),
# and Intern (fixed stipend with attendance factor). Override
# methods appropriately, store mixed objects in a list, and
# generate a polymorphic monthly payroll report with total
# expenditure.

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:5} {self.name:12} {self.department:12} {type(self).__name__:18} Rs. {self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance

# Sample monthly data; attendance is a fraction between 0 and 1.
employees = [
    FullTimeEmployee("E01", "Amit", "CSE", 40000, 8000, 4000, 2000),
    PartTimeEmployee("E02", "Neha", "Library", 300, 60),
    Intern("E03", "Riya", "Admin", 10000, 0.9)
]
print("MONTHLY PAYROLL REPORT")
total = 0
for employee in employees:
    employee.display_info()
    total += employee.calculate_salary()
print(f"Total monthly expenditure: Rs. {total:,.2f}")
