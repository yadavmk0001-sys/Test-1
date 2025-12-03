a = int(input("Type no.1 : "))
s = int(input("Type no.2 : "))
d = int(input("Type no.3 : "))

if a>s and a>d:
    print("A is largest")
elif s>a and s>d:
    print("S is the largest")
else:
    print("d is the largest")