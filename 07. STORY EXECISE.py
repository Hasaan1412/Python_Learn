# A STORY WHERE THE USER INPUTS AND STORY IS WRITTEN

name = input("Enter character name: ")
adjective = input("Enter a adjective: ")
age = int(input("Enter a age for character: "))
death_age = int(input("At what age the character dies: "))
years_left = death_age - age

print("")
print(f"{name} is an {adjective} person.")
print(f"His age is {age}, However he only has {years_left} years left to live!")
print("")