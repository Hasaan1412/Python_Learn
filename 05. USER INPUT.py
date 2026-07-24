# HOW TAKE USER INPUT
# input ()
# RETURS ENTERED DATA AS STRING

a = input()
print (a)


input("What is your age ")


name = input("What is your name ")
print (f"Hello {name}")


age = input("Enter your age")
# age = age + 1 (WILL GIVE ERROR AS CANT CONTACTINATE STRINGS)
age = int(age) #CHANGES TO INTEGER SO CAN DO
age = age + 1
# OR
age = int(input("Enter your age"))