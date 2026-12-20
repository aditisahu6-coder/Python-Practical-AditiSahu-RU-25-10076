# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department,
                 stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * (self.attendance / 100)


employees = []

while True:
    print("\n--- UNIVERSITY PAYROLL SYSTEM ---")
    print("1. Full-Time Employee")
    print("2. Part-Time Employee")
    print("3. Intern")
    print("4. Generate Payroll Report")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        dept = input("Department: ")
        salary = float(input("Base salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))

        employees.append(
            FullTimeEmployee(
                emp_id, name, dept, salary, hra, da, bonus
            )
        )
        print("Full-time employee added.")

    elif choice == "2":
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        dept = input("Department: ")
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))

        employees.append(
            PartTimeEmployee(emp_id, name, dept, rate, hours)
        )
        print("Part-time employee added.")

    elif choice == "3":
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        dept = input("Department: ")
        stipend = float(input("Fixed stipend: "))
        attendance = float(input("Attendance percentage: "))

        employees.append(
            Intern(emp_id, name, dept, stipend, attendance)
        )
        print("Intern added.")

    elif choice == "4":
        print("\n--- MONTHLY PAYROLL REPORT ---")
        total = 0

        if not employees:
            print("No employee records available.")

        for emp in employees:
            emp.display_info()
            salary = emp.calculate_salary()
            print("Monthly Salary:", salary)
            print("----------------------")
            total += salary

        print("Total Payroll Expenditure:", total)

    elif choice == "5":
        print("Exiting payroll system.")
        break

    else:
        print("Invalid choice. Try again.")
