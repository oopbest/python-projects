def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "1": ("➕ Add", "+", add),
    "2": ("➖ Subtract", "-", subtract),
    "3": ("✖️  Multiply", "*", multiply),
    "4": ("➗ Divide", "/", divide),
}


def calculator():
    print("========= 🧮 CALCULATOR 🧮 =========")

    while True:
        print("\nSelect operation:")
        for key, (label, _, _) in OPERATIONS.items():
            print(f"{key}. {label}")

        choice = input("Enter choice (1/2/3/4): ").strip()

        if choice not in OPERATIONS:
            print("❌ Invalid choice. Please select a valid operation.")
            continue

        try:
            num1 = float(input("Enter first number: ").strip())
            num2 = float(input("Enter second number: ").strip())
        except ValueError:
            print("❌ Invalid input. Please enter numeric values.")
            continue

        label, symbol, func = OPERATIONS[choice]
        try:
            result = func(num1, num2)
            print(f"\n✅ {num1:g} {symbol} {num2:g} = {result:g}")
        except ValueError as e:
            print(f"❌ Error: {e}")

        again = input("\nDo you want to perform another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("👋 Goodbye!")
            break


if __name__ == "__main__":
    calculator()