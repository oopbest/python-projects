import random


def play_game():
    secret_number = random.randint(1, 100)
    max_attempts = 10
    attempts = 0

    print("\n🎯 Welcome to the Guess the Number Game! 🎯")
    print(f"🤔 I'm thinking of a number between 1 and 100. You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        try:
            guess = int(input(f"\n🔢 Attempt {attempts + 1}/{max_attempts} - Enter your guess: ").strip())
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not 1 <= guess <= 100:
            print("Your guess must be between 1 and 100. Please try again.")
            continue

        attempts += 1

        if guess < secret_number:
            print("⬆️ Too low! Try a higher number.")
        elif guess > secret_number:
            print("⬇️ Too high! Try a lower number.")
        else:
            attempt_word = "attempt" if attempts == 1 else "attempts"
            print(f"🎉 Congratulations! You guessed the number {secret_number} correctly in {attempts} {attempt_word}.")
            return

    print(f"😢 Sorry, you've run out of attempts. The number was {secret_number}.")


if __name__ == "__main__":
    while True:
        play_game()
        play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if play_again != "y":
            print("👋 Thanks for playing! Goodbye!")
            break


