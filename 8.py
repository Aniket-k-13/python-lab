import datetime

# Get input from user
day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))

# Try to create a date object
try:
    date = datetime.date(year, month, day)
    print("The entered date is valid:", date)
except ValueError:
    print("Invalid date! Please check day, month, or year.")
    
