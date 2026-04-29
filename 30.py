numbers = [int(x) for x in input("Enter numbers: ").split()]
for num in numbers:
    if num % 10 == 5:
        print(f"Square of {num}: {num**2}")