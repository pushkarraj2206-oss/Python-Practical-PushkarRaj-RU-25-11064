# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 2 | Question: 2.2

operations_count = 0


def track_operation():
    global operations_count
    operations_count += 1


def read_int(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if value < minimum:
            print(f"Value must be at least {minimum}.")
            continue
        return value


def read_number_list(prompt):
    while True:
        try:
            return [float(x) for x in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("Invalid list. Enter numbers separated by spaces.")


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def binary_search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if values[mid] < target:
        return binary_search(values, target, mid + 1, high)
    return binary_search(values, target, low, mid - 1)


def final_price(price, discount=10, tax=5):
    track_operation()
    return price - price * discount / 100 + price * tax / 100


def scope_demo():
    operations_count_local = 100
    track_operation()
    return operations_count_local


def recursion_menu():
    n = read_int("Enter n for Fibonacci and factorial (0-20): ")
    if n > 20:
        print("Please enter a value up to 20.")
        return
    print(f"First {n + 1} Fibonacci numbers: {[fibonacci(i) for i in range(n + 1)]}")
    track_operation()
    print(f"{n}! = {factorial(n)}")
    track_operation()
    values = read_number_list("Enter list of numbers for recursive sum and search: ")
    print(f"Recursive sum = {recursive_sum(values)}")
    track_operation()
    ordered = sorted(values)
    print(f"Sorted list: {ordered}")
    if ordered:
        try:
            target = float(input("Enter value to search: ").strip())
        except ValueError:
            print("Invalid search value.")
            return
        index = binary_search(ordered, target, 0, len(ordered) - 1)
        print(f"Found at index {index}" if index != -1 else "Value not found.")
        track_operation()


def arguments_scope_menu():
    try:
        price = float(input("Enter item price: ").strip())
    except ValueError:
        print("Invalid price.")
        return
    print(f"Default arguments (10% discount, 5% tax) : {final_price(price):.2f}")
    print(f"Keyword arguments (discount=25)          : {final_price(price, discount=25):.2f}")
    print(f"Keyword arguments (tax=18, discount=0)   : {final_price(price, tax=18, discount=0):.2f}")
    local_value = scope_demo()
    print(f"Local variable inside function           : {local_value}")
    print(f"Global operations_count so far           : {operations_count}")


def pipeline_menu():
    data = read_number_list("Enter a list of numbers (including negatives): ")
    non_negative = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.9, 2), non_negative))
    squared = list(map(lambda x: x ** 2, evens))
    print(f"Original data          : {data}")
    print(f"Negatives removed      : {non_negative}")
    print(f"Even numbers           : {evens}")
    print(f"10% discounted values  : {discounted}")
    print(f"Squares of evens       : {squared}")
    track_operation()


while True:
    print("\n===== Functional Data Pipeline & Recursive Toolkit =====")
    print("1. Recursive toolkit")
    print("2. Default/keyword arguments & scope")
    print("3. Lambda / filter / map pipeline")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        recursion_menu()
    elif choice == "2":
        arguments_scope_menu()
    elif choice == "3":
        pipeline_menu()
    elif choice == "4":
        print(f"Total operations executed: {operations_count}")
        print("Exiting. Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1 to 4.")
