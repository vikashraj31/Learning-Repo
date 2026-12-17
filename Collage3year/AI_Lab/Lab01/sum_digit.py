a = int(input("Enter the number: "))

sum = 0
rev = 0
n = a

while n > 0:
    curr = n % 10

    sum = sum + curr
    rev = rev * 10 + curr

    n = n // 10

print("Sum of digits:", sum)
print("Reverse of number:", rev)