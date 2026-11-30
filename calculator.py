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


def solve_suvat(u, v, a, s, t):
    known = {}
    for key, val in [("u", u), ("v", v), ("a", a), ("s", s), ("t", t)]:
        if val is not None:
            known[key] = val

    if len(known) != 3:
        return None, f"please provide exactly 3 values (got {len(known)})"

    notes = []
    changed = True
    while changed:
        changed = False

        if "v" not in known and {"u", "a", "t"} <= known.keys():
            known["v"] = known["u"] + known["a"] * known["t"]
            changed = True
        if "u" not in known and {"v", "a", "t"} <= known.keys():
            known["u"] = known["v"] - known["a"] * known["t"]
            changed = True
        if "a" not in known and {"v", "u", "t"} <= known.keys() and known["t"] != 0:
            known["a"] = (known["v"] - known["u"]) / known["t"]
            changed = True
        if "t" not in known and {"v", "u", "a"} <= known.keys() and known["a"] != 0:
            known["t"] = (known["v"] - known["u"]) / known["a"]
            changed = True

        if "s" not in known and {"u", "a", "t"} <= known.keys():
            known["s"] = known["u"] * known["t"] + 0.5 * known["a"] * known["t"] ** 2
            changed = True
        if "a" not in known and {"s", "u", "t"} <= known.keys() and known["t"] != 0:
            known["a"] = 2 * (known["s"] - known["u"] * known["t"]) / known["t"] ** 2
            changed = True
        if "u" not in known and {"s", "a", "t"} <= known.keys() and known["t"] != 0:
            known["u"] = (known["s"] - 0.5 * known["a"] * known["t"] ** 2) / known["t"]
            changed = True

        if "s" not in known and {"u", "v", "t"} <= known.keys():
            known["s"] = (known["u"] + known["v"]) / 2 * known["t"]
            changed = True
        if "t" not in known and {"s", "u", "v"} <= known.keys() and (known["u"] + known["v"]) != 0:
            known["t"] = 2 * known["s"] / (known["u"] + known["v"])
            changed = True

        if "s" not in known and {"v", "u", "a"} <= known.keys() and known["a"] != 0:
            known["s"] = (known["v"] ** 2 - known["u"] ** 2) / (2 * known["a"])
            changed = True
        if "u" not in known and {"v", "a", "s"} <= known.keys():
            inner = known["v"] ** 2 - 2 * known["a"] * known["s"]
            if inner >= 0:
                known["u"] = math.sqrt(inner)
                changed = True
                notes.append("u taken as positive root")
        if "v" not in known and {"u", "a", "s"} <= known.keys():
            inner = known["u"] ** 2 + 2 * known["a"] * known["s"]
            if inner >= 0:
                known["v"] = math.sqrt(inner)
                changed = True
                notes.append("v taken as positive root")

    missing = {"u", "v", "a", "s", "t"} - known.keys()
    if missing:
        return None, "cannot determine: " + ", ".join(sorted(missing))
    return known, "; ".join(notes)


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
