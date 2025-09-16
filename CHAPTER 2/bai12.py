# Bài 12. Tính tiền bữa ăn
meal = float(input("Enter meal cost: "))
tax = meal*0.05
tip = meal*0.18
total = meal+tax+tip
print("Meal:", format(meal,".2f"))
print("Tax:", format(tax,".2f"))
print("Tip:", format(tip,".2f"))
print("Total:", format(total,".2f"))