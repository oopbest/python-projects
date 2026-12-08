def get_letter_grade(score: float) -> str:
    """Return the letter grade for a numeric score."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"


print("📊 Grade Calculator 📊")

scores = []

while True:
    user_input = input("Enter a test score (or 'done' to finish): ").strip()
    if user_input.lower() == "done":
        break

    try:
        score = float(user_input)
    except ValueError:
        print("❌ Please enter a valid number or 'done'.")
        continue

    if score < 0 or score > 100:
        print("❌ Please enter a score between 0 and 100.")
        continue

    scores.append(score)
    average_score = sum(scores) / len(scores)
    letter_grade = get_letter_grade(average_score)
    print(f"📈 Average score: {average_score:.2f} | Your letter grade is: {letter_grade}")

if scores:
    final_average = sum(scores) / len(scores)
    final_grade = get_letter_grade(final_average)
    print("\n👋 Goodbye! Here are your final results:")
    print(f"✅ Final Average Score: {final_average:.2f}")
    print(f"🎓 Final Letter Grade: {final_grade}")
else:
    print("\nℹ️ No scores were entered.")