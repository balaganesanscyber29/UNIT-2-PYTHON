import random
print("Welcome to Number Guessing Game!")
print("I am thinking of a number between 1 and 10.")

number = random.randint(1, 10)
attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == number:
        print("Correct! You guessed it!")
        print("You guessed in", attempts, "attempts.")
        break
    elif guess > number:
        print("Too High!")
    else:
        print("Too Low!")
