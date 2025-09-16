# Bài 5: Viết một chương trình nhập vào 1 chuỗi. Sau đó, xuất ra màn hình: 
# 5 ký tự cuối cùng; 5 ký tự đầu tiên. 
# 4 chuỗi trên một dòng cách 1 khoảng trắng.
# 4 chuỗi trên 4 dòng.

st = input("Enter your string: ")
first_five_characters = st[:5]
last_five_characters = st[-5:]
four_str_one_line = 4 * (st + " ")
four_str_four_line = 4 * (st + "\n")

print("First five characters are: " + first_five_characters)
print("Last five characters are: " + last_five_characters)
print("Four strings of one line are: " + four_str_one_line)
print("Four strings of four line are: \n" + four_str_four_line)