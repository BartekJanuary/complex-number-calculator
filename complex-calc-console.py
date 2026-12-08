def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "you must be messing with me, stop it."
    return a / b

def read_number(text):
    # from what I understood in the PYTON docs, pyton for some reason uses j instead of i for complex numbers. Honestly worse than C++ pointers.
    number = input(text).replace(" ", "").replace("i", "j")
    return complex(number)


while True:
    print("\nEnter numbers like this: 3+4i, 2-i, 5, 7i")
    a = read_number("Enter the first number: ")
    operator = input("Enter the operation (+, -, *, /): ")
    b = read_number("Enter the second number: ")

    if operator == "+":
        print("Result:", add(a, b))
    elif operator == "-":
        print("Result:", subtract(a, b))
    elif operator == "*":
        print("Result:", multiply(a, b))
    elif operator == "/":
        print("Result:", divide(a, b))
    else:
        print("Unknown operation")

    quit_program = input("Do you want to quit the program? (y/n): ")
    if quit_program == "y":
        break