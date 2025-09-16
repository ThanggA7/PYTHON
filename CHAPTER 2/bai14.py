
# Bài 14. Trung bình cộng n số
n = int(input("Enter n: "))
total = 0
for i in range(n):
    x = float(input(f"Enter number {i+1}: "))
    total += x
print("Average:", total/n)