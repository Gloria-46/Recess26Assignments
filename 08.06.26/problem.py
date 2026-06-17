number = 69
attempts = 0
while attempts < 3:
    guess = int(input("Enter a number between 0 and 100: "))
    if guess == number:
        print("Correct!")
        break
    elif guess < number:
        print("Lower than secret number.")
    elif guess > number:
        print ("Higher than secret number. ")
    
    attempts += 1

print(f"Correct number is {number}.")