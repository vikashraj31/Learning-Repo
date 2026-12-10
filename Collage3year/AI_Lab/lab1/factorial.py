def find_factorial(n):
    ans = 1

    for i in range(1 , n+1):
        ans = ans * i
    return ans


n = int(input("Enter the no please : "))

if n < 0:
    print("Factorial not possible")
else:
    print("Factorial:",find_factorial(n))
