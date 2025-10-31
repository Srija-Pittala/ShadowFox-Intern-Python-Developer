import random

WORDS = {
    "Animals": ["elephant", "giraffe", "kangaroo", "dolphin", "tiger"],
    "Fruits": ["mango", "banana", "strawberry", "orange", "grape"],
    "Technology": ["python", "computer", "database", "algorithm", "network"],
}

HANGMAN_STAGES = [
    """
      +---+
          |
          |
          |
         ===
    """,
    """
      +---+
      O   |
          |
          |
         ===
    """,
    """
      +---+
      O   |
      |   |
          |
         ===
    """,
    """
      +---+
      O   |
     /|   |
          |
         ===
    """,
    """
      +---+
      O   |
     /|\\  |
          |
         ===
    """,
    """
      +---+
      O   |
     /|\\  |
     /    |
         ===
    """,
    """
      +---+
      O   |
     /|\\  |
     / \\  |
         ===
    """,
]

MAX_ATTEMPTS = len(HANGMAN_STAGES) - 1

def get_random_word():
    """Choose a random category and word."""
    category = random.choice(list(WORDS.keys()))
    word = random.choice(WORDS[category])
    return category, word.lower()

def display_state(word, guessed, attempts):
    """Display hangman and current progress."""
    print(HANGMAN_STAGES[attempts])
    print("Word: ", " ".join([ch if ch in guessed else "_" for ch in word]))
    print(f"Guessed Letters: {', '.join(sorted(guessed))}")
    print(f"Attempts Left: {MAX_ATTEMPTS - attempts}\n")

def play_game():
    """Main game loop."""
    category, word = get_random_word()
    guessed = set()
    attempts = 0

    print("🎯 Welcome to Hangman!")
    print(f"Hint: The word is related to **{category}**\n")

    while attempts < MAX_ATTEMPTS:
        display_state(word, guessed, attempts)
        guess = input("Enter a letter (or type 'hint'): ").lower()

        if guess == "hint":
            for ch in word:
                if ch not in guessed:
                    print(f"💡 Hint: Try the letter '{ch}'\n")
                    break
            continue

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single letter.\n")
            continue

        if guess in guessed:
            print("⚠️ You've already guessed that letter.\n")
            continue

        guessed.add(guess)
        if guess not in word:
            attempts += 1
            print("❌ Wrong guess!")
        else:
            print("✅ Good guess!")

        if all(ch in guessed for ch in word):
            print(f"\n🎉 You guessed it! The word was '{word}'.")
            break
    else:
        print(HANGMAN_STAGES[attempts])
        print(f"\n💀 Game over! The word was '{word}'.")

    # Offer Replay
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again.startswith("y"):
        play_game()
    else:
        print("👋 Thanks for playing Hangman!")

if __name__ == "__main__":
    play_game()