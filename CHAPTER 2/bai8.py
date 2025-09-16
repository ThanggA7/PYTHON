import math
a = float(input("Enter side of equilateral triangle: "))
p = (3*a)/2
S = math.sqrt(p*(p-a)*(p-a)*(p-a))
print("Equilateral triangle area:", S)