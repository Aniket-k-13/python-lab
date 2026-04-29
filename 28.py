num = int(input("Enter a number: "))
if num % 3 == 0 and num % 15 == 0:
    print("Divisible by both 3 and 15")
elif num % 3 == 0:
    print("Divisible by 3 only")
elif num % 15 == 0:
    print("Divisible by 15 only")
else:
    print("Not divisible by 3 or 15")