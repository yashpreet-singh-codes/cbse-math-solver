import math

def solve_quadratic(a, b, c):
    if a == 0:
        return "Not a quadratic equation (a cannot be 0)."
    
    discriminant = b**2 - 4*a*c
    print(f"Discriminant (D) = {discriminant}")
    
    if discriminant > 0:
        root1 = (-b + math.sqrt(discriminant)) / (2*a)
        root2 = (-b - math.sqrt(discriminant)) / (2*a)
        return f"Two distinct real roots: {root1:.2f} and {root2:.2f}"
    elif discriminant == 0:
        root = -b / (2*a)
        return f"One repeated real root: {root:.2f}"
    else:
        return "No real roots (complex roots)."

print("--- CBSE Quadratic Equation Solver ---")
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))
print(solve_quadratic(a, b, c))
