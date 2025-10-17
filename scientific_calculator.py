# scientific_calculator.py

import math

def calculator():
    print("=== Python Scientific Calculator ===")
    while True:
        print("\nSelect operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power (x^y)")
        print("6. Square Root")
        print("7. Sine (in degrees)")
        print("8. Cosine (in degrees)")
        print("9. Tangent (in degrees)")
        print("10. Quit")

        choice = input("Enter choice (1-10): ")

        if choice == "10":
            print("Exiting Calculator. Goodbye!")
            break

        if choice in ["1","2","3","4","5"]:
            num1 = float(input("Enter first number: "))
            if choice != "5":
                num2 = float(input("Enter second number: "))

            if choice == "1":
                print("Result:", num1 + num2)
            elif choice == "2":
                print("Result:", num1 - num2)
            elif choice == "3":
                print("Result:", num1 * num2)
            elif choice == "4":
                if num2 == 0:
                    print("Error: Division by zero!")
                else:
                    print("Result:", num1 / num2)
            elif choice == "5":
                print("Result:", num1 ** float(input("Enter power value: ")))

        elif choice == "6":
            num = float(input("Enter number: "))
            if num < 0:
                print("Error: Negative number!")
            else:
                print("Result:", math.sqrt(num))

        elif choice in ["7","8","9"]:
            angle = float(input("Enter angle in degrees: "))
            radians = math.radians(angle)
            if choice == "7":
                print("Result:", math.sin(radians))
            elif choice == "8":
                print("Result:", math.cos(radians))
            elif choice == "9":
                print("Result:", math.tan(radians))
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    calculator()
