import random

print("🔀 WORD SCRAMBLER 🔀")

while True:
    word = input("Enter a word to scramble (or 'quit' to exit): ").strip()

    if word.lower() == "quit":
        print("👋 Goodbye!")
        break

    if not word:
        print("❌ Please enter a valid word.")
        continue

    letters = list(word)
    random.shuffle(letters)
    scrambled = "".join(letters)
    print(f"Scrambled word: {scrambled}")