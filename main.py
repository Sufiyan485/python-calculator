def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"

def average(a, b):
    return (a + b)/2

while True:
    while True:
        try:
            num1 = float(input("Enter the number 1 :- "))
            num2 = float(input("Enter the number 2 :- "))
            break
        except ValueError:
            print("Please Enter a number")
            
    print("Operations:- ")
    print("Press 1. for Addition")
    print("Press 2. for Subtraction")
    print("Press 3. for Multiplication")
    print("Press 4. for Division")
    print("Press 5. for Average")

    while True:
        try:
            choice = int(input("Enter your choice :- "))

            if 1 <= choice <= 5:
                break

            else:
                print("Enter a choice between (1-5)")
                
        except ValueError:
            print("Please enter a number")

    if choice == 1:
        print(f"{num1} + {num2} = {addition(num1, num2)}")

    elif choice == 2:
        print(f"{num1} - {num2} = {subtraction(num1, num2)}")

    elif choice == 3:
        print(f"{num1} * {num2} = {multiplication(num1, num2)}")

    elif choice == 4:
        print(f"{num1} / {num2} = {division(num1, num2)}")

    elif choice == 5:
        print(f"({num1} + {num2}) / 2 = {average(num1, num2)}")

    while True:    
        repeat = input("Do you want to calculate again (y/n) :- ").lower()

        if repeat in ("y", "yes"):
            break

        elif repeat in ("n", "no"):
            break

        else:
            print("Please enter y or n")

    if repeat in ("y", "yes"):
        continue

    else:
        break

    
