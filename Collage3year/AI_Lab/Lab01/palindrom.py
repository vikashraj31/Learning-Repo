s = int(input("Enter a no: "))
real_no = s
rev = 0
while s > 0:
    curr = s % 10
    rev = rev *10 +curr
    s = s//10

if (real_no == rev ):
    print("Yes the no is palindrom no ", real_no)
else:
    print("No the no is palindrom no ", real_no)