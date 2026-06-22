x = 5
y = 6

#or operator
if (x == 5) or (y == 6):
    print("Both are true.")
if (x == 5) or (y != 6):
    print("Only one needs to be true.")
if (x < 5) or (y < 6):
    print("It won't work.")
else: 
    print("Both are false.")

#and operator
if (x == 5) and (y == 6):
    print("Both are true.")
if (x == 5) and (y < 6):
    print("It won't work")
else: 
    print("One was false.")

if x is y: 
    print(True)
else: 
    print(False)