# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 2 | Question: 2.3

import math


class NegativeSqrtError(Exception):
    pass


class UndefinedTangentError(Exception):
    pass


history = []
stats = {"attempted": 0, "failed": 0}

OPERATIONS = {
    "1": ("Addition", 2),
    "2": ("Subtraction", 2),
    "3": ("Multiplication", 2),
    "4": ("Division", 2),
    "5": ("Power", 2),
    "6": ("Square root", 1),
    "7": ("Logarithm (natural)", 1),
    "8": ("Sine (degrees)", 1),
    "9": ("Cosine (degrees)", 1),
    "10": ("Tangent (degrees)", 1),
}


def compute(choice, a, b=None):
    if choice == "1":
        return a + b
    if choice == "2":
        return a - b
    if choice == "3":
        return a * b
    if choice == "4":
        return a / b
    if choice == "5":
        return math.pow(a, b)
    if choice == "6":
        if a < 0:
            raise NegativeSqrtError("Cannot take the square root of a negative number.")
        return math.sqrt(a)
    if choice == "7":
        return math.log(a)
    if choice == "8":
        return math.sin(math.radians(a))
    if choice == "9":
        return math.cos(math.radians(a))
    if choice == "10":
        if a % 180 == 90:
            raise UndefinedTangentError("Tangent is undefined at this angle.")
        return math.tan(math.radians(a))


def show_menu():
    print("\n===== Scientific Calculator =====")
    for key, (label, _) in OPERATIONS.items():
        print(f"{key:>2}. {label}")
    print("11. Show calculation history")
    print("12. Exit")


while True:
    show_menu()
    choice = input("Enter your choice (1-12): ").strip()

    if choice == "12":
        print("Exiting calculator. Goodbye!")
        break
    if choice == "11":
        if not history:
            print("No calculations recorded yet.")
        for number, entry in enumerate(history, start=1):
            print(f"{number}. {entry}")
        continue
    if choice not in OPERATIONS:
        print("Invalid choice. Please select 1 to 12.")
        continue

    label, arity = OPERATIONS[choice]
    stats["attempted"] += 1
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: ")) if arity == 2 else None
        result = round(compute(choice, a, b), 10)
    except ZeroDivisionError:
        stats["failed"] += 1
        print("Error: Division by zero is not allowed.")
    except NegativeSqrtError as error:
        stats["failed"] += 1
        print(f"Error: {error}")
    except UndefinedTangentError as error:
        stats["failed"] += 1
        print(f"Error: {error}")
    except OverflowError:
        stats["failed"] += 1
        print("Error: The result is too large to be represented.")
    except ValueError as error:
        stats["failed"] += 1
        print(f"Error: Invalid input or math domain error ({error}).")
    else:
        expression = f"{label}({a}" + (f", {b}" if b is not None else "") + f") = {result}"
        history.append(expression)
        print(f"Result: {result}")
    finally:
        print(f"[Audit] Attempted: {stats['attempted']} | Successful: {len(history)} | Failed: {stats['failed']}")
