# MAKE CALCULOR FOR 2 NUMBER THINGS

a = float(input("Enter number 1: "))
b = float(input("Enter number 2: "))
sign = input("Enter operator: ")

if sign == "+":
    print(f"Answer is {a+b}")
elif sign == "-":
    print(f"Answer is {a-b}")
elif sign == "x":
    print(f"Answer is {a*b}")
elif sign == "/":
    print(f"Answer is {a/b}")
else:
    print('Invalid sign')

