class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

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

    def salary(self):
        if self.hours is None and self.rest_days is not None:
            hours = self.get_hours(self.rest_days)
        else:
            hours = self.hours
            
       
        if self.email is None and self.name is not None:
            self.email = self.get_email(self.name)
            
        if hours is None:
            return None
            
        return hours * self.hourly_payment
# Создаем сотрудника без часов и email
emp = EmployeeSalary("Иван", rest_days=2)

# Вызываем методы класса напрямую
print(EmployeeSalary.get_hours(2))  # 40
print(EmployeeSalary.get_email("Иван"))  # Иван@email.com

# Меняем почасовую ставку через метод класса
EmployeeSalary.set_hourly_payment(500)

# Расчет зарплаты через метод экземпляра
print(emp.salary())  # 40 * 500 = 20000
print(emp.email)  # Иван@email.com