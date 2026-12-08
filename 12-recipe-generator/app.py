import random

print("🍳 RANDOM RECIPE GENERATOR 🍳")

flavors = ["sweet", "salty", "spicy", "savory"]
methods = ["baked", "fried", "grilled", "steamed"]
proteins = ["chicken", "beef", "tofu", "fish"]
veggies = ["broccoli", "carrots", "spinach", "peppers"]
carbs = ["rice", "pasta", "potatoes", "quinoa"]

while True:
    recipe = (
        f"{random.choice(flavors)} {random.choice(methods)} {random.choice(proteins)} "
        f"with {random.choice(veggies)} and {random.choice(carbs)}"
    ).capitalize()
    print(f"\n🍽️ {recipe}")

    again = input("\nGenerate another recipe? (y/n): ").strip().lower()
    if again != "y":
        print("👋 Enjoy your meal!")
        break