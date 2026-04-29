num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

if num1 > num2 and num1 > num3:
    print(num1, "is greater than both", num2, "and", num3)
elif num1 < num2 and num1 < num3:
    print(num1, "is less than both", num2, "and", num3)
else:
    print(num1, "is neither greater than nor less than both", num2, "and", num3)