import random

target = random.randint(1,100)

guess = int(input("Guess the number: "))
while guess != target:
    if guess < target:
        print("Lower than the secret number.")
    else:
        print("Higher than the secret number.")
    guess = int(input("Guess again: "))
print("Congratulations! You guessed the correct number.")
print(f"The secret number was {target}.")