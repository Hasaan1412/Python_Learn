# FIND THE CIRCUMFERENCE OF A CIRCLE
# FORMULA = 2 X pi x r
import math

radius = float(input("Enter the radius: "))
answer = 2 * radius * math.pi
round_answer = round(answer, 2)
print(f"The circumference is {round_answer} cm")

# NOW THE AREA
# FORMULA = pi X r^2

radius = float(input("Enter the radius: "))
answer = math.pi * radius ** 2 # OR math.pi * pow(radius, 2)
round_answer = round(answer, 2)
print(f"The area is: {round_answer} cm^2")