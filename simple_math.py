
def fictorial(a1):

    fact=1
    for i in range(a1,0,-1):
        fact=fact*i
    print(fact)



def isprime(a1):
    for i in range(2,a1-1):
        if a1%i==0:
            print("not prime")
            break
        else:
            print("prime")
            break


def ispostive(a1):
    if a1>0:
        print("positive")
    elif a1<0:
        print("negative")
    else:
        print("zero")

