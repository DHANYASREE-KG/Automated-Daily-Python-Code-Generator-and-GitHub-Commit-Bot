"""
Employee Payroll Models.

Calculates net pay for Salaried and Hourly staff using polymorphism.
"""

from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, emp_id: str, name: str):
        self.emp_id = emp_id
        self.name = name

    @abstractmethod
    def calculate_paycheck(self) -> float:
        """Calculate gross pay for the pay period."""


class SalariedEmployee(Employee):
    def __init__(self, emp_id: str, name: str, annual_salary: float):
        super().__init__(emp_id, name)
        self.annual_salary = annual_salary

    def calculate_paycheck(self) -> float:
        # 26 bi-weekly pay periods per year
        return self.annual_salary / 26


class HourlyEmployee(Employee):
    def __init__(self, emp_id: str, name: str, hourly_rate: float, hours_worked: float):
        super().__init__(emp_id, name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_paycheck(self) -> float:
        regular_hours = min(40.0, self.hours_worked)
        overtime_hours = max(0.0, self.hours_worked - 40.0)
        return (regular_hours * self.hourly_rate) + (overtime_hours * self.hourly_rate * 1.5)


if __name__ == "__main__":
    print("=== Employee Payroll ===")
    staff: list[Employee] = [
        SalariedEmployee("E1", "Dana", 104_000.0),
        HourlyEmployee("E2", "Leo", 25.0, 45.0),
    ]
    for emp in staff:
        print(f"[{emp.emp_id}] {emp.name:10s} -> Paycheck: ${emp.calculate_paycheck():.2f}")
