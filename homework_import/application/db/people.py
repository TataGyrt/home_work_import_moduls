from datetime import datetime

class Employee:
    def __init__(self, id: int, name: str, position: str, monthly_salary: float):
        self.id = id
        self.name = name
        self.position = position
        self.monthly_salary = monthly_salary
        self.hire_date = datetime.now().date()

    def __str__(self):
        return (f"{self.name} ({self.position}) - {self.monthly_salary} руб | "
                f"Принят: {self.hire_date}")


def get_employees():
    return []


print("Вызвана функция get_employees")



