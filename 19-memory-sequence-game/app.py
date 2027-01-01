import os
import random
import time

DIFFICULTIES = {
    "1": ("Easy", 2.5),
    "2": ("Medium", 1.5),
    "3": ("Hard", 0.8),
}


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def show_instructions():
    print(
        """🎮 MEMORY SEQUENCE GAME
⚡ Repeat the sequence of numbers shown. The sequence will get longer each round!

Instructions:
1. You will see a sequence of numbers.
2. Repeat the sequence exactly as shown (spaces optional, e.g. 3 7 2 or 372).
3. The sequence will get longer each round.
4. If you make a mistake, the game ends.
5. Try to beat your high score!
"""
    )


def choose_difficulty():
    print("Select Difficulty:")
    for key, (label, seconds) in DIFFICULTIES.items():
        print(f"  {key}. {label} ({seconds}s)")

    while True:
        choice = input("\nChoose (1-3, default 2): ").strip() or "2"
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Please enter 1, 2, or 3.")


def memory_sequence_game():
    high_score = 0

    while True:
        clear_screen()
        show_instructions()
        if high_score > 0:
            print(f"🏆 Current High Score: {high_score}\n")

        difficulty_name, display_time = choose_difficulty()
        input(f"\n[{difficulty_name} mode - {display_time}s] Press Enter to start...")

        sequence = []
        score = 0

        while True:
            sequence.append(random.randint(1, 9))
            round_num = len(sequence)

            clear_screen()
            print(f"🧠 Round {round_num} ({difficulty_name}) — Memorize this sequence:\n")
            print("   " + " ".join(map(str, sequence)))
            time.sleep(display_time)

            clear_screen()
            print(f"🧠 Round {round_num} ({difficulty_name})")
            answer = input("Your answer: ").strip().replace(" ", "")
            expected = "".join(map(str, sequence))

            if answer == expected:
                score += 1
                print("✅ Correct! Get ready for the next round...")
                time.sleep(1)
            else:
                print(f"❌ Wrong! The correct sequence was: {' '.join(map(str, sequence))}")
                break

        print(f"\n🏁 Game Over! Your score: {score}")
        if score > high_score:
            high_score = score
            print(f"🎉 New High Score: {high_score}!")
        else:
            print(f"🏆 High Score: {high_score}")

        play_again = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again not in ("yes", "y"):
            print("👋 Thanks for playing!")
            break


if __name__ == "__main__":
    memory_sequence_game()



