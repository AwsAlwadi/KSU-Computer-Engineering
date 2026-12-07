import random

secret = random.randint(1,20)
attempt = 0
while True:
    guess = input("Guess a number between 1 and 20: ")
    attempt += 1
    if guess < secret:
        print("Your guess is too low.")
    elif guess > secret:
        print("Your guess is too high.")
    else:
        print("You guessed correctly! you got it in {attempt} tries")