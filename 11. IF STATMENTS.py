# IF STATEMNTS
# IF HAPPENS IF CONDITION TRUE
# ELSE HAPPENS IF CONDITION FALSE

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to sign up")
elif age < 0:
    print("How tf are you typing")
elif age >= 100:
    print("To old to sign up")
else:
    print("In-eglibile to sign up")


# ORDER OF ELIF MATTER ALOT LIKE SEE WHICH CONDITION
# FOR COMPARISON OPERATOR = IS ==

response = input("Do you want food: ")
if response == "Yes":  
    print("Here is your food")
else:
    print("Shut up")

# NO BOOLEAN FOR USER INPUT AS SEE LENGHT
# CAN USE BOOLEAN LIKE THIS

online = True
if online == False:
    print("User is offline!")
else:
    print("User is online!")

