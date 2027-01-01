import random
import time

WIN_RULES = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock",
}

CHOICES = {
    "1": "rock",
    "r": "rock",
    "rock": "rock",
    "2": "paper",
    "p": "paper",
    "paper": "paper",
    "3": "scissors",
    "s": "scissors",
    "scissors": "scissors",
}

EMOJIS = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️",
}


def show_rules():
    print("🎮 Rock, Paper, Scissors!")
    print(
        """Rules:
- 🪨 Rock beats ✂️ Scissors
- ✂️ Scissors beats 📄 Paper
- 📄 Paper beats 🪨 Rock
- First player to reach 3 points wins the game
"""
    )


def get_player_choice():
    while True:
        raw = input("Choose (1/r) Rock, (2/p) Paper, (3/s) Scissors: ").strip().lower()
        if raw in CHOICES:
            return CHOICES[raw]
        print("⚠️ Invalid choice. Please enter rock/paper/scissors (or r/p/s, 1/2/3).")


def animate_computer_choice():
    steps = ["🪨 Rock...", "📄 Paper...", "✂️ Scissors...", "💥 Shoot!"]
    for step in steps:
        print(f"\r{step:<20}", end="", flush=True)
        time.sleep(0.3)
    print("\r" + " " * 20 + "\r", end="", flush=True)


def determine_winner(player, computer):
    if player == computer:
        return "tie"
    if WIN_RULES[player] == computer:
        return "player"
    return "computer"


def play_game():
    target_score = 3
    show_rules()

    while True:
        player_score = 0
        computer_score = 0
        round_num = 1

        while player_score < target_score and computer_score < target_score:
            print(f"--- Round {round_num} ---")
            player = get_player_choice()
            animate_computer_choice()
            computer = random.choice(list(WIN_RULES.keys()))

            print(
                f"You chose {EMOJIS[player]} {player.capitalize()} | "
                f"Computer chose {EMOJIS[computer]} {computer.capitalize()}"
            )

            result = determine_winner(player, computer)
            if result == "tie":
                print("🤝 It's a tie!")
            elif result == "player":
                player_score += 1
                print("✅ You win this round!")
            else:
                computer_score += 1
                print("❌ Computer wins this round!")

            print(f"📊 Score: You {player_score} - {computer_score} Computer\n")
            round_num += 1

        if player_score == target_score:
            print("🏆 Congratulations! You won the game!")
        else:
            print("🤖 Game Over! Computer won the game!")

        play_again = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again not in ("yes", "y"):
            print("👋 Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    play_game()


