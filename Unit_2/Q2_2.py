# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 2
# Question Number: 2.2
# Functional Data Pipeline & Recursive Toolkit
# Create a menu-driven utility featuring: (a) recursive functions
# for Fibonacci sequence, factorial, and recursive list
# sum/binary search, (b) functions demonstrating default
# arguments, keyword arguments, and local vs. global
# scope tracking total operations executed, and (c) a data-
# transformation pipeline using lambda, filter(), and
# map() to clean negative numbers, extract evens, and
# compute discounted/squared values on a user-supplied list.

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def list_sum(data):
    if not data:
        return 0
    return data[0] + list_sum(data[1:])

def binary_search(data, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if data[mid] == target:
        return mid
    if target < data[mid]:
        return binary_search(data, target, low, mid - 1)
    return binary_search(data, target, mid + 1, high)

def record(label="Operation"):
    global operations
    local_message = label + " completed"
    operations += 1
    print(local_message, "| Total operations:", operations)

def pipeline(data, discount=10):
    clean = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    print("Clean:", clean)
    print("Evens:", evens)
    print("Discounted:", list(map(lambda x: round(x * (1 - discount / 100), 2), clean)))
    print("Squared:", list(map(lambda x: x ** 2, evens)))

while True:
    print("\n1. Fibonacci  2. Factorial  3. List sum  4. Binary search  5. Pipeline  0. Exit")
    choice = input("Choice: ")
    try:
        if choice == "0":
            break
        elif choice == "1":
            n = int(input("Number of terms (0-25): "))
            if not 0 <= n <= 25:
                raise ValueError("Use 0-25 terms.")
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Number (0-100): "))
            if not 0 <= n <= 100:
                raise ValueError("Use 0-100.")
            print(factorial(n))
        elif choice in ("3", "4", "5"):
            data = list(map(int, input("Enter integers separated by spaces: ").split()))
            if choice == "3":
                print("Sum:", list_sum(data))
            elif choice == "4":
                data.sort()
                target = int(input("Search for: "))
                print("Sorted list:", data)
                print("Index (-1 means not found):", binary_search(data, target, 0, len(data) - 1))
            else:
                pipeline(data, discount=10)  # Keyword argument
        else:
            print("Invalid choice.")
            continue
        if choice == "5":
            record(label="Pipeline")
        else:
            record()  # Default argument
    except (ValueError, RecursionError) as e:
        print("Error:", e)
print("Total operations:", operations)
