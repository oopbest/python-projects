import random

CHOICES = ("heads", "tails")

print("🪙 COIN FLIP GAME 🪙")
print("Enter 'heads' or 'tails' to guess the outcome of a coin flip. ✨")

while True:
    user_guess = input("\nEnter your guess (heads/tails): ").strip().lower()

    if user_guess not in CHOICES:
        print("❌ Please enter 'heads' or 'tails'.")
        continue

    coin_flip = random.choice(CHOICES)
    print(f"The coin landed on: {coin_flip}")

    if user_guess == coin_flip:
        print("🎉 You guessed correctly!")
    else:
        print("😢 Sorry, better luck next time.")

    while True:
        again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if again in ("y", "n"):
            break
        print("❌ Please enter 'y' or 'n'.")

    if again == "n":
        print("👋 Thanks for playing!")
        break