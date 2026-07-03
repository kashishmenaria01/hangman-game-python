import random

# List of predefined words
words = ["python", "computer", "program", "internship", "developer"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
wrong_attempts = 0

print("=================================")
print("       WELCOME TO HANGMAN")
print("=================================")

while wrong_attempts < max_attempts:

    # Display the word with underscores
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong Attempts Left:", max_attempts - wrong_attempts)

    # Check if player has guessed the word
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        wrong_attempts += 1
        print("Wrong Guess!")

else:
    print("\n❌ Game Over!")
    print("The correct word was:", word)
