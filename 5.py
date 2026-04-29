 # Function to calculate sum of digits of a number
def sum_of_digits(number):
    total = 0
    while number > 0:
        total += number % 10   # Add last digit to total
        number = number // 10  # Remove last digit
    return total

# Find perfect squares with digit sum < 10 in a given range
start = 1
end = 200
result = []

for num in range(start, end + 1):
    root = int(num ** 0.5)       # Find square root
    if root * root == num:       # Check if perfect square
        if sum_of_digits(num) < 10:
            result.append(num)   # Add number to list

print("Perfect squares with digit sum less than 10:")
print(result)



    
