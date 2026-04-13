class Shepes:
    def __init__(self, color):
        self.color = color
    def info(self):
        print(self.color)
    def sides(self):
        print("sides")
class Circle(Shepes):
    def __init__(self, color):
        super().__init__(color)
    def info(self):
        print(self.color)
    def sides(self):
        print("0")

class Rectangle(Shepes):
    def __init__(self, color):
        super().__init__(color)
    def info(self):
        print(self.color)
    def sides(self):
        print("4")
info=Circle("red")
info1=Rectangle("blue")
info.info()
info.sides()
print("---")

info1.info()
info1.sides()

