import math
radius = float(input("Enter radius: "))
if radius > 0:
    area = math.pi * radius**2
    circumference = 2 * math.pi * radius
    print(f"Area: {area:.2f}, Circumference: {circumference:.2f}")
else:
    print("Radius must be positive")