class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, rest_days, email=None):
        hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name, hours=None, rest_days=None):
        email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, payment):
        cls.hourly_payment = payment

    def salary(self):
        if self.hours is None:
            return None
        return self.hours * self.hourly_payment
    
# Создаем объекты с помощью альтернативных конструкторов
emp1 = EmployeeSalary.get_hours("Иван", rest_days=2, email="ivan@company.com")
print(f"Иван: часы = {emp1.hours}, зарплата = {emp1.salary()}")
# Вывод: Иван: часы = 40, зарплата = 16000

emp2 = EmployeeSalary.get_email("Мария", hours=35, rest_days=1)
print(f"Мария: email = {emp2.email}, зарплата = {emp2.salary()}")
# Вывод: Мария: email = Мария@email.com, зарплата = 14000

# Обычный конструктор
emp3 = EmployeeSalary("Петр", hours=40, rest_days=2, email="petr@company.com")
print(f"Петр: зарплата = {emp3.salary()}")
# Вывод: Петр: зарплата = 16000

# Меняем почасовую оплату
EmployeeSalary.set_hourly_payment(500)
print(f"Иван после повышения: зарплата = {emp1.salary()}")
# Вывод: Иван после повышения: зарплата = 20000