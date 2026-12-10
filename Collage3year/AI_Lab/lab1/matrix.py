m = int(input("Enter number of rows: "))
n = int(input("Enter number of columns: "))

a = []

print("Enter matrix elements:")

for i in range(m):
    row = []
    for j in range(n):
        x = int(input())
        row.append(x)
    a.append(row)

print("Original Matrix:")
for i in range(m):
    for j in range(n):
        print(a[i][j], end=" ")
    print()

print("Transpose Matrix:")
for j in range(n):
    for i in range(m):
        print(a[i][j], end=" ")
    print()