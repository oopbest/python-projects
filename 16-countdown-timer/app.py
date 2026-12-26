import time

print("========= ⏱️ COUNTDOWN TIMER ⏱️ =========")
print("⭐ Count down from your chosen seconds ⭐")

while True:
    user_input = input("\n⏰ Enter the number of seconds to count down from: ").strip()

    try:
        seconds = int(user_input)
        if seconds <= 0:
            raise ValueError
    except ValueError:
        print("❌ Please enter a positive whole number.")
        continue

    print(f"\nStarting countdown from {seconds} seconds...")
    for remaining in range(seconds, 0, -1):
        print(f"⏳ {remaining} seconds remaining...")
        time.sleep(1)
    print("\n🔔 Time's up!")

    again = input("\nStart another countdown? (y/n): ").strip().lower()
    if again != "y":
        print("👋 Goodbye!")
        break