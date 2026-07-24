# STRING EXERCISE (VALIDATING USERS INPUT)
# 1. BE NO MORE THEN 12 CHARACTERS
# 2. HAVE NO SPACES
# 3. MUST NOT HAVE DIGITS

words = input("Enter a string: ")
if len(words) > 12:
    print ("Must be less then 12 characters")
elif words.count(" ") > 0:
    print ("Must have no spaces")
elif words.isalpha() != True:
    print ("There must be no digits")
else:
    print("Accepted")