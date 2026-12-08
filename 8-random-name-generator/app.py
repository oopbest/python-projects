import random

FIRST_PARTS = ["El", "Ara", "Thor", "Kael", "Ly", "Drak", "Syl", "Val", "Mor", "Zan"]
MIDDLE_PARTS = ["", "a", "o", "en", "il", "or", "ar", "yn"]
LAST_PARTS = ["dor", "riel", "ion", "win", "gar", "thas", "mir", "vash", "lyn", "orn"]

print("🧙 FANTASY NAME GENERATOR 🧙")

try:
    number_of_names = int(input("How many fantasy names would you like to generate? ").strip())
except ValueError:
    print("❌ Please enter a valid whole number.")
else:
    if number_of_names <= 0:
        print("❌ Please enter a number greater than 0.")
    else:
        for _ in range(number_of_names):
            name = (
                f"{random.choice(FIRST_PARTS)}"
                f"{random.choice(MIDDLE_PARTS)}"
                f"{random.choice(LAST_PARTS)}"
            )
            print(name)