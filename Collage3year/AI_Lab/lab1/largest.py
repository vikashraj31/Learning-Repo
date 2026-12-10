a = int(input("Enter no 1 :"))
b = int(input("Enter no 2 :"))
c = int(input("Enter no 3 :"))

max = 0 

if (a>b and a > c):
    print("A is the largest ", a)
elif (b>a and b >c):
    print("B is the largest ", b)
else:
    print("C is largest ", c)