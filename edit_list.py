list1 = [[7,9],[4]]

def insert():
    n = int(input("n="))
    m = int(input("m="))
    list1.append([n,m])
    print(list1)

insert()
print("----")
def delete():
    list1.pop()
    print(list1)
print("----")

def update():
    list1.insert(0,[1,2])
    print(list1)


