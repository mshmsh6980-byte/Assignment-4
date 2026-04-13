class Animal:
    def __init__(self,color,age):
        self.color = color
        self.age = age
        def voice(self):
            print("animal makes a sound")
        def show_info(self):
            print(f"animal :{self.color} {self.age}")
class Dog(Animal):
    def __init__(self,color,age):
        super().__init__(color,age)
    def voice(self):
            print("Dog asys:woof woof ")
    def show_info(self):
            print("Dog age: ",self.age)
            print("Dog color: ",self.color)
class Sheep(Animal):
    def __init__(self,color,age):
        super().__init__(color,age)
    def voice(self):
            print("sheep says:Baa Baa")
    def show_info(self):
            print("sheep age: ",self.age)
            print("sheep color: ",self.color)
dog1 = Dog("red",5)
sheep1 = Sheep("blue",8)

dog1.voice()
dog1.show_info()
print("-----")
sheep1.voice()
sheep1.show_info()



