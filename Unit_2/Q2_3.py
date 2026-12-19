# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator & Logger
# Build a modular scientific calculator supporting arithmetic,
# power, square root, logarithm, and trigonometric operations
# using the math module. Implement comprehensive try-
# except-else-finally blocks handling ValueError,
# ZeroDivisionError, OverflowError, and a custom
# exception (e.g., NegativeSqrtError). Maintain an in-
# memory dictionary/list history of valid calculations and print
# an audit status in finally.

import math

class NegativeSqrtError(Exception):
    pass

def calculate(op, a, b=0):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b
    if op == "power":
        return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot find square root of a negative number.")
        return math.sqrt(a)
    if op == "log":
        return math.log(a)
    if op == "sin":
        return math.sin(math.radians(a))
    if op == "cos":
        return math.cos(math.radians(a))
    if op == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Invalid operation.")

history = []
while True:
    print("\n+, -, *, /, power, sqrt, log, sin, cos, tan, history, exit")
    op = input("Operation: ").lower()
    if op == "exit":
        break
    if op == "history":
        for item in history:
            print(item)
        continue
    status = "Failed"
    try:
        a = float(input("Enter number (angle in degrees for trig): "))
        b = float(input("Enter second number: ")) if op in ("+", "-", "*", "/", "power") else 0
        result = calculate(op, a, b)
        if not math.isfinite(result):
            raise OverflowError("Result is not finite.")
    except ValueError as e:
        print("Value error:", e)
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except OverflowError as e:
        print("Overflow:", e)
    except NegativeSqrtError as e:
        print(e)
    else:
        print("Result:", result)
        history.append({"operation": op, "a": a, "b": b, "result": result})
        status = "Successful"
    finally:
        print("Audit:", status)
