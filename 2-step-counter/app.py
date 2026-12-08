print("🚶 STEP COUNTER 🚶")

goal_steps = input("👯 What is your daily step goal? ").strip()
taken_steps = input("🦵 How many steps have you taken today? ").strip()

if taken_steps.isdigit() and goal_steps.isdigit():
    taken_steps = int(taken_steps)
    goal_steps = int(goal_steps)

    if taken_steps >= goal_steps:
        print("🎉 Congratulations! You've reached your step goal for today!")
    else:
        remaining_steps = goal_steps - taken_steps
        print(f"💪 Keep going! You need {remaining_steps} more steps to reach your goal.")
else:
    print("❌ Please enter valid positive numbers for both steps.")