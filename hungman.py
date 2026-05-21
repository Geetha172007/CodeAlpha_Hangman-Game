import random
# --------------------------------------------
# PREDEFINED WORD LIST
# --------------------------------------------
words = ["python", "computer", "network", "coding", "program"]

# Select random word
secret_word = random.choice(words)

# Variables
guessed_letters = []
wrong_guesses = 0
max_wrong = 6
score = 0

# --------------------------------------------
# GAME INSTRUCTIONS
# --------------------------------------------
print("===================================")
print("       WELCOME TO HANGMAN")
print("===================================")

print("\nInstructions:")
print("1. Guess the hidden word one letter at a time.")
print("2. You can make only 6 wrong guesses.")
print("3. Correct guess = +10 marks")
print("4. Wrong guess = -2 marks")
print("5. Repeating a letter will not change score.")
print("6. Win by guessing the complete word.\n")

# --------------------------------------------
# MAIN GAME LOOP
# --------------------------------------------
while wrong_guesses < max_wrong:

    # Display current progress
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Current Score:", score)
    print("Guessed Letters:", guessed_letters)

    # Check if word completed
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word!")
        break

    # User input
    guess = input("\nEnter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only ONE alphabet letter.")
        continue

    # Check repeated guess
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Correct guess
    if guess in secret_word:
        print("✅ Correct Guess!")
        score += 10

    # Wrong guess
    else:
        print("❌ Wrong Guess!")
        wrong_guesses += 1
        score -= 2

# --------------------------------------------
# GAME OVER SECTION
# --------------------------------------------
if wrong_guesses == max_wrong:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)

# --------------------------------------------
# FINAL RESULT
# --------------------------------------------
print("\n===================================")
print("            FINAL RESULT")
print("===================================")

print("Final Score:", score)

# Marks / Grade Detection
if score >= 50:
    print("Grade: A")
elif score >= 35:
    print("Grade: B")
elif score >= 20:
    print("Grade: C")
else:
    print("Grade: Needs Improvement")

print("Thanks for playing Hangman!")