# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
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
        print(f"{self.emp_id:<7}{self.name:<18}{self.department:<14}"
              f"{type(self).__name__:<20}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        # HRA and DA are monthly amounts in rupees.
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        if not 0 <= attendance <= 100:
            raise ValueError("Attendance must be a percentage from 0 to 100.")
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100


def main():
    staff = [
        FullTimeEmployee("E101", "Asha Rao", "CSE", 50000, 10000, 5000, 2000),
        PartTimeEmployee("E102", "Dev Roy", "Physics", 600, 36),
        Intern("E103", "Nina Jain", "Library", 10000, 90),
        FullTimeEmployee("E104", "Kabir Shah", "Maths", 42000, 8400, 4200, 1500),
        Intern("E105", "Riya Das", "CSE", 12000, 95),
    ]
    print("UNIVERSITY MONTHLY PAYROLL")
    print(f"{'ID':<7}{'Name':<18}{'Department':<14}{'Contract':<20}{'Pay (Rs.)':>12}")
    print("-" * 71)
    for employee in staff:
        employee.display_info()
    expenditure = sum(employee.calculate_salary() for employee in staff)
    print("-" * 71)
    print(f"{'Total monthly expenditure (Rs.)':<59}{expenditure:>12,.2f}")


if __name__ == "__main__":
    main()
