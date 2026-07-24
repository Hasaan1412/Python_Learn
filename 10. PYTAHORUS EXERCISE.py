# FIND THE HYPOTENOUS OF A SIDE
# FORMULA = H^2 = P^2 + B^2 
import math
a = float(input("Enter prependicular lenght: "))
b = float(input("Enter base lenght: "))
answer = math.sqrt(pow(a,2) + b**2)  #DID BOTH POWERS HERES
round_answer = round(answer,2)
print(f"The hypotenous is: {round_answer} cm")