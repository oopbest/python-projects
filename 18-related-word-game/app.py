import random
import time

word_pairs = {
    "sky": ["blue", "cloud", "sun", "air", "bird"],
    "ocean": ["water", "wave", "fish", "beach", "salt"],
    "fire": ["heat", "flame", "burn", "smoke", "ash"],
    "tree": ["leaf", "branch", "forest", "wood", "root"],
    "mountain": ["peak", "rock", "climb", "snow", "trail"],
    "river": ["stream", "flow", "bank", "waterfall", "current"],
    "desert": ["sand", "dune", "cactus", "heat", "oasis"],
    "city": ["building", "street", "traffic", "crowd", "urban"],
    "music": ["song", "melody", "instrument", "rhythm", "band"],
    "book": ["page", "author", "story", "library", "read"],
}


def word_association_game():
    time_limit = 10
    print("🎮 WORD ASSOCIATION GAME")
    print(f"⚡ Respond with a related word within {time_limit} seconds. Faster answers earn more points!")

    score = 0
    rounds = 0

    while True:
        word, related_words = random.choice(list(word_pairs.items()))
        rounds += 1
        print(f"\nWord: {word}")

        start_time = time.perf_counter()
        response = input("Your related word: ").strip().lower()
        elapsed_time = time.perf_counter() - start_time

        if elapsed_time > time_limit:
            print(f"⏰ Time's up! ({elapsed_time:.2f}s > {time_limit}s) +0 points")
        elif response in related_words:
            points = max(1, round(time_limit - elapsed_time))
            score += points
            print(f"✅ Correct! +{points} points (Time: {elapsed_time:.2f}s)")
        else:
            print(f"❌ Incorrect. Related words were: {', '.join(related_words)}")

        play_again = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again not in ("yes", "y"):
            break

    print(f"\n🏁 Game Over! 🏆 Final score: {score} points ({rounds} rounds)")


if __name__ == "__main__":
    word_association_game()
