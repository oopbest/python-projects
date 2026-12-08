import random

print("WORD SCRAMBLE GAME")

WORDS = ["python", "programming", "developer", "function", "variable", "loop", "condition", "algorithm"]

def scramble_word(word: str) -> str:
    """Shuffle the letters of a word until it differs from the original."""
    if len(set(word)) <= 1:
        return word

    word_letters = list(word)
    while True:
        random.shuffle(word_letters)
        scrambled = "".join(word_letters)
        if scrambled != word:
            return scrambled 


while True:
    word_to_guess = random.choice(WORDS)
    scrambled_word = scramble_word(word_to_guess)

    print(f"\nScrambled word: {scrambled_word}")
    user_guess = input("Your guess: ").strip().lower()

    if user_guess == word_to_guess:
        print("🎉 Correct! You guessed the word!")
    else:
        print(f"❌ Incorrect. The correct word was: {word_to_guess}")

    play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
    if play_again != "y":
        print("👋 Thanks for playing!")
        break