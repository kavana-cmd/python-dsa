from collections import namedtuple

Employee = namedtuple("Employee", ["name", "age"])


emp1 = Employee("Kavana M G", "29")

emp1._replace(name="Kavana Naik")
emp2 = emp1._replace(name="Kavana Naik")

print(emp1)
print((emp2))