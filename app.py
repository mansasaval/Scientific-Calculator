import math

def calculator():
    print("---- Scientific Calculator ----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Sin")
    print("6. Cos")
    print("7. Tan")
    print("8. Log (base 10)")
    print("9. Natural Log (ln)")
    print("10. Square")
    print("11. Square Root")
    print("12. Power")
    print("0. Exit")

    while True:
        choice = int(input("\nEnter choice: "))

        if choice == 0:
            print("Calculator Closed")
            break

        elif choice in [1, 2, 3, 4, 12]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                print("Result:", a + b)
            elif choice == 2:
                print("Result:", a - b)
            elif choice == 3:
                print("Result:", a * b)
            elif choice == 4:
                print("Result:", a / b)
            elif choice == 12:
                print("Result:", math.pow(a, b))

        elif choice in [5, 6, 7, 8, 9, 10, 11]:
            x = float(input("Enter number: "))

            if choice == 5:
                print("sin:", math.sin(math.radians(x)))
            elif choice == 6:
                print("cos:", math.cos(math.radians(x)))
            elif choice == 7:
                print("tan:", math.tan(math.radians(x)))
            elif choice == 8:
                print("log:", math.log10(x))
            elif choice == 9:
                print("ln:", math.log(x))
            elif choice == 10:
                print("square:", x * x)
            elif choice == 11:
                print("square root:", math.sqrt(x))

        else:
            print("Invalid Choice")

calculator()
