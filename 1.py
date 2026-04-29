import math
base=2.3
height=6.7
angle_degree=60
angle_radian=math.radians(angle_degree)
hypotenuse=height/math.sin(angle_radian)
print(f"Hypotenuse = {hypotenuse:.2f}")