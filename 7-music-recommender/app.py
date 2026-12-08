import random

GENRES = {
    "pop": [
        "'Blinding Lights' by The Weeknd",
        "'Levitating' by Dua Lipa",
        "'Watermelon Sugar' by Harry Styles",
    ],
    "rock": [
        "'Bohemian Rhapsody' by Queen",
        "'Stairway to Heaven' by Led Zeppelin",
        "'Hotel California' by Eagles",
    ],
    "hip-hop": [
        "'Lose Yourself' by Eminem",
        "'HUMBLE.' by Kendrick Lamar",
        "'Sicko Mode' by Travis Scott",
    ],
}

available_genres = ", ".join(GENRES)

print("🎵 MUSIC RECOMMENDER 🎵")

genre = input(f"Select a genre ({available_genres}): ").strip().lower()

if genre in GENRES:
    song = random.choice(GENRES[genre])
    print(f"You selected {genre.title()}! Try listening to: {song}")
else:
    print(f"😭 Invalid genre selection. Please choose from {available_genres}.")