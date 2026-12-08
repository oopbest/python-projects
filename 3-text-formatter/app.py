print("🔊 TEXT CAPITALIZER 🔊")

text = input("💬 Enter your text: ")

# select format
print("\nSelect an format:")
print("✨ 1. UPPERCASE")
print("👀 2. lowercase")
print("🍦 3. Title Case")
print("🚀 4. Sentence case")

# choose your format
option = input("Choose a format (1-4): ").strip()

if option == "1":
    formatted_text = text.upper()
elif option == "2":
    formatted_text = text.lower()
elif option == "3":
    formatted_text = text.title()
elif option == "4":
    formatted_text = text.capitalize()
else:
    formatted_text = None
    print("\n❌ Invalid option. Please choose 1-4.")

if formatted_text is not None:
    print(f"\nFormatted text: {formatted_text}")