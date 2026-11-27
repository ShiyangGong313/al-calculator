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
        print("q. quit")

        choice = input("choose operation: ").strip().lower()
        if choice == "q":
            print("bye")
            break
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
