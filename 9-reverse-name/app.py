print("🔄 REVERSE NAME GENERATOR 🔄")

while True:
    name = input("\nEnter your name: ").strip()

    if not name:
        print("❌ Please enter a valid name.")
        continue

    reversed_name = name[::-1]
    print(f"Your name reversed is: {reversed_name}")
    print(f"In a parallel universe, your name would be: {reversed_name.title()}!")

    while True:
        again = input("\nTry another name? (y/n): ").strip().lower()
        if again in ("y", "n"):
            break
        print("❌ Please enter 'y' or 'n'.")

    if again == "n":
        print("👋 Goodbye!")
        break