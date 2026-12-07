# Number Guessing Game (Assignment 2)

A simple command-line Python game where the player tries to guess a randomly generated number between 1 and 20.

## How It Works

1. The program selects a random secret integer between **1** and **20** using Python's built-in `random` module.
2. The user is prompted to enter a guess.
3. After each guess, the program provides feedback:
   - `"Your guess is too low."` if the guess is smaller than the secret number.
   - `"Your guess is too high."` if the guess is larger than the secret number.
4. Once the user guesses the correct number, the program congratulates the player and displays the total number of attempts taken.

## Requirements

- Python 3.x

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the folder containing `Assignment_2.py`.
3. Run the script using:

```bash
python Assignment_2.py
```

## Example Output

```text
Guess a number between 1 and 20: 10
Your guess is too low.
Guess a number between 1 and 20: 15
Your guess is too high.
Guess a number between 1 and 20: 13
You guessed correctly! you got it in 3 tries
```

## File Structure

- `Assignment_2.py` — Main Python script containing the game logic.
- `README.md` — Project documentation.