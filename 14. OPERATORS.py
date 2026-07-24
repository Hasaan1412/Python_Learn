# LOGICAL OPERATORS
# EVALUATE MULTIPLE CONDITIONS
# OR (EVEN IF ONE TRUE)
# AND (BOTH NEED TO BE TRUE)
# NOT (INVERTS THE CONDITION) (MAINLY BOOLEAN)
# ALL LOGICAL OPERATOR ARE LOWERCASE 

temp = 15
rain = False
if temp >= 40 or rain == True:
    print("Outdoor even cancelled")
elif temp < 40 and rain == False:
    print("Go outside")