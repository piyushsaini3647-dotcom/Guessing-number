import random

number = random.randint(1, 10)   # computer picks a number between 1 and 10
tries = 0

print("🎯 Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 10\n")

while True:
    guess = int(input("Enter your guess: "))
    tries += 1

    if guess == number:
        print(f"✔ Correct! You guessed it in {tries} tries.")
        break
    elif guess < number:
        print("Too low! Try again.\n")
    else:
        print("Too high! Try again.\n")