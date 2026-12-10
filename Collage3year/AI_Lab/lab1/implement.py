stack = []

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        a = int(input("Enter element: "))
        stack.append(a)
        print("Element inserted")

    elif ch == 2:
        if len(stack) == 0:
            print("Stack is empty")
        else:
            print("Deleted element:", stack.pop())

    elif ch == 3:
        print("Stack:", stack)

    elif ch == 4:
        break

    else:
        print("Invalid choice")