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
        real_part = -b/(2*a)
        imag_part = math.sqrt(-discriminant)/(2*a)
        return(f"Two complex roots:{real_part:.2f} + {imag_part:.2f}i"
               f"and{real_part:.2f} - {imag_part:.2f}i")
def find_vertex(a, b, c):
    h = -b / (2 * a)
    k = a * (h**2) + b * h + c
    point_type = "Minimum" if a > 0 else "Maximum"
    return f"Vertex ({point_type} point): ({h:.2f}, {k:.2f})"
def vietas_analysis(a, b, c):
    sum_roots = -b/a
    prod_roots = c/a
    sum_squares = (sum_roots**2) - (2 * prod_roots)
    return (f"Vieta's Analysis -> Sum of roots: {sum_roots:.2f} | "
            f"Product of roots: {prod_roots:.2f} | "
            f"Sum of squares: {sum_squares:.2f} | ")
print("--- CBSE Quadratic Equation Solver ---")
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))
print(solve_quadratic(a, b, c))
print(find_vertex(a, b, c))
print(vietas_analysis(a, b, c))
