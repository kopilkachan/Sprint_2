class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        # Автоматический расчёт часов из rest_days
        if hours is None and rest_days is not None:
            self.hours = self.get_hours(rest_days)
        else:
            self.hours = hours
        # Автоматическая генерация email
        self.email = self.get_email(name) if email is None else email
        self.rest_days = rest_days

    @classmethod
    def get_hours(cls, rest_days):
        if rest_days is None:
            return None
        return (7 - rest_days) * 8

    @classmethod
    def get_email(cls, name):
        if name is None:
            return None
        return f"{name}@email.com"

    @classmethod
    def set_hourly_payment(cls, payment):
        cls.hourly_payment = payment

    # ИСПРАВЛЕНО: добавлен self как первый параметр
    def salary(self, hours=None):
        if hours is None:
            hours = self.hours
        return hours * self.hourly_payment  # self.hourly_payment вместо EmployeeSalary

# Тестирование
emp = EmployeeSalary("Иван", rest_days=2)
print(EmployeeSalary.get_hours(2))      # 40
print(EmployeeSalary.get_email("Иван"))  # Иван@email.com
print(emp.email)                         # Иван@email.com (автогенерация)

EmployeeSalary.set_hourly_payment(500)
print(emp.salary())                      # 40 * 500 = 20000