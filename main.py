#Day-3  Number Guessing Game

import random

print("=" * 40)
print("            NUMBER GUESSING GAME")
print("=" * 40)

#Generate a random game
secret_number = random.randint(1,30)

attempts = 0

print("I have selected a number between 1 and 30")
print("can you guess it?")

#start the game
while True:
    guess =int(input("\n Enter your guess: "))

    attempts +=1

    if guess > secret_number:
        print("Too high! Try a smaller number.")
    elif guess < secret_number:
        print("Too low! Try a larger number.")
    else:
        print("\n Congratulations! You guessed correctly!")
        print("Secret number: ",secret_number)
        print("Total attempts: ",attempts)
        break

print("=" * 40)
