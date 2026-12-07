import random

secret_number = random.randint(1, 20)
attempts_count = 0

print("Welcome to the Number Guessing Game!")
print("I picked a number between 1 and 20. Try to guess it.")

while True:
    user_input = input("Enter your guess: ")

    if not user_input.isdigit():
        print("Please enter a valid whole number.")
        continue

    guess = int(user_input)

    if guess < 1 or guess > 20:
        print("The number must be between 1 and 20.")
        continue

    attempts_count += 1

    if guess < secret_number:
        print("Your guess is too low. Try a higher number.")
    elif guess > secret_number:
        print("Your guess is too high. Try a lower number.")
    else:
        print(f"Nice job! You found the number ({secret_number}) in {attempts_count} attempts.")
        break