VOWELS = "aeiou"

print("🔤 VOWEL COUNTER 🔤")

while True:
    text = input("\nEnter some text (or 'quit' to exit): ").strip()

    if text.lower() == "quit":
        print("👋 Goodbye!")
        break

    if not text:
        print("❌ Please enter some text.")
        continue

    vowel_count = sum(1 for char in text.lower() if char in VOWELS)
    print(f"The number of vowels in the text is: {vowel_count}")