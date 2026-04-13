class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def greeting(self):
        print(f"Hello {self.name}")
name = Person("Ali", 22)
name.greeting()