PI = 3.14 

radius = float(input("Enter the radius of the circle: "))

if radius > 0:
    area = PI * radius * radius  
    circumference = 2 * PI * radius  

    print("The area of the circle is:", area)
    print("The circumference of the circle is:", circumference)
else:
    print("Invalid radius. Please enter a positive value.")