import random

# List of words
words = ["python", "coding", "computer", "student", "laptop"]

# Randomly choose one word
secret_word = random.choice(words)

print("=================================")
print("     WELCOME TO HANGMAN GAME")
print("=================================")

# Create hidden word
display = []

for letter in secret_word:
    display.append("_")

# Number of chances
lives = 6

# Game loop
while "_" in display and lives > 0:

    print("\nWord:", " ".join(display))

    # Take input from user
    guess = input("Enter a letter: ").lower()

    # Check guessed letter
    if guess in secret_word:

        for position in range(len(secret_word)):
            if secret_word[position] == guess:
                display[position] = guess

        print("✅ Correct Guess!")

    else:
        lives -= 1
        print("❌ Wrong Guess!")
        print("Remaining Chances:", lives)

# Final Result
if "_" not in display:
    print("\n🎉 Congratulations!")
    print("You guessed the word:", secret_word)
else:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)