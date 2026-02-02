import random

# Step 1: Word list
words = ["apple", "banana", "grapes", "orange", "mango"]

# Step 2: Random word selection
word = random.choice(words)

# Step 3: Setup
display = ["_"] * len(word)
guessed_letters = []
chances = 6

print("🎮 Welcome to Hangman Game!")
print("Guess the word letter by letter")

# Step 4: Game loop
while chances > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("Guessed letters:", guessed_letters)
    print("Remaining chances:", chances)

    guess = input("Enter a letter: ").lower()

    # Check already guessed
    if guess in guessed_letters:
        print("⚠️ Already guessed!")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in word:
        print("✅ Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        print("❌ Wrong guess!")
        chances -= 1

# Step 5: Result
if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over! The word was:", word)
