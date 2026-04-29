number = int(input("Enter a number: "))

if number % 5 == 0 and number % 10 == 0:
    print(number, "is divisible by both 5 and 10")
elif number % 5 == 0:
    print(number, "is divisible by 5")
elif number % 10 == 0:
    print(number, "is divisible by 10")
else:
    print(number, "is not divisible by 5 or 10")