num = input("Enter a 4-digit number: ")
if len(num) == 4 and num.isdigit():
    total = sum(int(digit) for digit in num)
    print("Sum of digits:", total)
else:
    print("Invalid input.")
