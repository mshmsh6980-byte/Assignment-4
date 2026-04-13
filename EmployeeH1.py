class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def displayname(self):
        print(f"car :{self.name} {self.age} " )
name=Person("John", 25)
name.displayname()
class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary
    def displaysalary(self):
        print(f"salary :{self.salary}")
salary = Employee("John", 25,555)
salary.displaysalary()



