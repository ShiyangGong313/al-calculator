import math


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("cannot divide by 0")
    return a / b

def solve_quadratic(a, b, c):
    if a == 0:
        print("a cannot be 0 - not a quadratic equation")
        return

    delta = b * b - 4 * a * c
    print(f"discriminant = {delta}")

    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"two real roots: x1 = {x1:.4f}, x2 = {x2:.4f}")
    elif delta == 0:
        x = -b / (2 * a)
        print(f"one repeated root: x = {x:.4f}")
    else:
        print("no real roots")


OPERATIONS = {
    "1": ("add", add),
    "2": ("subtract", subtract),
    "3": ("multiply", multiply),
    "4": ("divide", divide),
}

def main():
    while True:
        print("\n--- A-Level Calculator ---")
        for key, (name, _) in OPERATIONS.items():
            print(f"{key}. {name}")
        print("5. solve quadratic")
        print("q. quit")

        choice = input("choose operation: ").strip().lower()
        if choice == "q":
            print("bye")
            break

        if choice == "5":
            try:
                a = float(input("a = "))
                b = float(input("b = "))
                c = float(input("c = "))
            except ValueError:
                print("please enter numbers")
                continue
            solve_quadratic(a, b, c)
            continue

        if choice not in OPERATIONS:
            print("invalid option, try again")
            continue

        try:
            a = float(input("first number: "))
            b = float(input("second number: "))
        except ValueError:
            print("please enter numbers")
            continue

        name, func = OPERATIONS[choice]
        try:
            print(f"result: {func(a, b):.6g}")
        except ZeroDivisionError as e:
            print(f"error: {e}")

if __name__ == "__main__":
    main()
