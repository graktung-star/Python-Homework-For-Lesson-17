import math

angle_degrees = float(input("Enter an angle in degrees: "))

angle_radians = math.radians(angle_degrees)

sin_value = math.sin(angle_radians)
cos_value = math.cos(angle_radians)
tan_value = math.tan(angle_radians)

print(f"sin({angle_degrees}°) = {sin_value:.4f}")
print(f"cos({angle_degrees}°) = {cos_value:.4f}")
print(f"tan({angle_degrees}°) = {tan_value:.4f}")