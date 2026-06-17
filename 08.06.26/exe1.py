fname = input("Enter your first name: ")
lname = input("Enter your last name: ")
birth_year = int(input("Enter your birth year: "))
city = input("Enter your city: ")

current_year = 2026
age = current_year - birth_year

print(f"Hello! \n My name is {fname} {lname}. \n I am {age} years old. \n I live in {city}.")
