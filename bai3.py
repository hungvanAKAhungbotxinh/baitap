a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

# a) Sum and Product
print(f"Sum: {a + b + c}, Product: {a * b * c}")

# b) Difference of any two (Example: a - b)
print(f"Difference (a - b): {a - b}")

# c) Floor division, modulo, and exact division (Example: a and b)
if b != 0:
    print(f"Integer part: {a // b}")
    print(f"Remainder: {a % b}")
    print(f"Exact result: {a / b}")
