# Bài 15. Quy đổi giây sang hh:mm:ss
seconds = int(input("Enter seconds: "))
h = seconds//3600
m = (seconds%3600)//60
s = seconds%60
print(f"{h}:{m}:{s}")