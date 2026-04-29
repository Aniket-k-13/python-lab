num = int(input("Enter a 4-digit number: "))
reversed_num = 0
for i in range(4):
    reversed_num = reversed_num * 10 + num % 10
    num = num // 10
print(reversed_num)