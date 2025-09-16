# Bài 9. So sánh kết quả Bài 7 và Bài 8 với tam giác đều

import math

# Nhập cạnh tam giác đều
a = float(input("Enter side of equilateral triangle: "))

# Cách 1 (Bài 7): công thức với góc
C = math.pi / 3   # 60 độ = pi/3 rad
S1 = 0.5 * a * a * math.sin(C)

# Cách 2 (Bài 8): công thức Heron
p = (3 * a) / 2
S2 = math.sqrt(p * (p - a) * (p - a) * (p - a))

# In kết quả
print("Area by formula with angle (Bài 7):", S1)
print("Area by Heron formula (Bài 8):", S2)
