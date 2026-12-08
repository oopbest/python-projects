print("🎨 COLOR MIXER 🎨")

COLORS_MIXED = {
    frozenset({"red", "blue"}): "purple",
    frozenset({"red", "yellow"}): "orange",
    frozenset({"blue", "yellow"}): "green",
    frozenset({"blue", "green"}): "teal",
    frozenset({"red", "green"}): "brown",
    frozenset({"red", "pink"}): "pinkish red",
}

valid_colors = sorted({color for pair in COLORS_MIXED for color in pair})
colors_text = ", ".join(valid_colors)

while True:
    first_color = input(f"\nEnter the first color ({colors_text}): ").strip().lower()
    second_color = input(f"Enter the second color ({colors_text}): ").strip().lower()

    if first_color == second_color and first_color in valid_colors:
        print(f"The mixed color is: {first_color}")
    elif (pair := frozenset({first_color, second_color})) in COLORS_MIXED:
        print(f"Mixing '{first_color}' and '{second_color}' gives: {COLORS_MIXED[pair]}")
    else:
        print("Invalid color combination. Please enter valid colors.")

    again = input("\nMix another color? (y/n): ").strip().lower()
    if again != "y":
        print("👋 Happy mixing!")
        break