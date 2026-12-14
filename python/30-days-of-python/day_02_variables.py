"""Day 2 - Variables, built-in functions, and basic numeric calculations."""

import math

first_name = "Ermel"
country = "Honduras"
is_student = True

print(f"Name length: {len(first_name)} | Type of is_student: {type(is_student).__name__}")

# Basic arithmetic using clean variable separation (never assign print() to variables)
num_one = 5
num_two = 4
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
floor_division = num_one // num_two

print(f"Sum: {total}, Diff: {diff}, Product: {product}, Div: {division:.2f}, Floor: {floor_division}")

# Circle metrics with explicit type conversion
radius = 30.0
area_of_circle = math.pi * (radius ** 2)
circum_of_circle = 2 * math.pi * radius

print(f"Radius: {radius} -> Area: {area_of_circle:.2f}, Circumference: {circum_of_circle:.2f}")