import random

words = ["python", "computer", "program", "coding", "laptop"]

secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("Welcome to Hangman Game!")

while wrong_guesses < max_attempts:

    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"

    print("\nWord:", display)
    print("Attempts left:", max_attempts - wrong_guesses)

    if display == secret_word:
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

else:
    print("\nGame Over!")
    print("The word was:", secret_word)

print("Thanks for playing!")
