def largest(a, b, c):
    if a>b and a>c:
        print("A is the largest")
    elif b>a and b>c:
        print("B is the greatest")
    else:
        print("C is the largest")

a = int(input("Type no.1 : "))
b = int(input("Type no.2 : "))
c = int(input("Type no.3 : "))

a = largest(a, b, c)
print("Largest no. is ", a)