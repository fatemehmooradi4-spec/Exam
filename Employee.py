class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary
        self.overtime_hours = []

    def add_overtime(self, hours):
        if hours > 0:
            self.overtime_hours.append(hours)
        else:
            print("Khata: Meghdare saate ezafe bayad mosbat bashad.")

    def calculate_total_pay(self):
        overtime_rate = 50000
        return self.salary + sum(self.overtime_hours) * overtime_rate

    def __str__(self):
        return (
            f"Nam: {self.name} | "
            f"Code karmandi: {self.employee_id} | "
            f"Hoghughe nahayi: {self.calculate_total_pay()} Toman"
        )

    def __gt__(self, other):
        if not isinstance(other, Employee):
            return NotImplemented
        return self.calculate_total_pay() > other.calculate_total_pay()

def get_employee_info(number):
    print(f"\nEttelaat karmand shomare {number}:")

    employee_id = input("Code karmandi ra vared konid: ")
    name = input("Name karmand ra vared konid: ")
    salary = int(input("Hoghughe paye ra be Toman vared konid: "))

    employee = Employee(employee_id, name, salary)

    count = int(input("Tedade saathaye ezafe ra vared konid: "))

    for i in range(count):
        hours = float(input(f"Sa'ate ezafeye {i + 1} ra vared konid: "))
        employee.add_overtime(hours)

    return employee


emp1 = get_employee_info(1)
emp2 = get_employee_info(2)

print("\nEttelaate nahayiye karmandan:")
print(emp1)
print(emp2)

if emp1 > emp2:
    print(f"{emp1.name} hoghughe nahayie bishtari darad.")
elif emp2 > emp1:
    print(f"{emp2.name} hoghughe nahayie bishtari darad.")
else:
    print("Hoghughe nahayiye har do karmand barabar ast.")
