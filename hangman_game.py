
import random

words = ["apple", "mango", "python", "school", "computer"]

word = random.choice(words)

guessed_letters = []
wrong_attempts = 0
max_attempts = 6

print("Welcome to Hangman Game!")
print("Guess the hidden word.")
print("You have 6 wrong attempts.")

while wrong_attempts < max_attempts:

    display = ""

    for letter in word:
        if letter in guessed_letters:
            display = display + letter + " "
        else:
            display = display + "_ "

    print("\nWord:", display)

    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You guessed the word!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Good guess!")
    else:
        wrong_attempts = wrong_attempts + 1
        print("Wrong guess!")
        print("Remaining attempts:", max_attempts - wrong_attempts)

if wrong_attempts == max_attempts:
    print("\nGame Over!")
    print("The correct word was:", word)

print("\nThank you for playing!")
