#MENU BASED CALCULATOR

while True:
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exist")

    choice = int(input("enter your choice"))
    if choice ==5:
        print("calculator closed")
        break
    num1 = float(input("enter first number:"))
    num2 = float(input("enter second number:"))

    if choice == 1:
        print("Result:", num1+num2)

    elif choice == 2:
        print("Result:",num1 - num2)

    elif choice == 3:
        print("Result:",num1 * num2)

    elif choice == 4:
        if num2!= 0:
            print("Result:",num1/num2)
        else:
            print("Cannot divide by zero")

    else:
        print("invalid choice")


