print("📝 Character Type Checker 📝")

char = input("Enter a single character: ")

# Check if the input is a single character
if len(char) != 1:
    print("Error: Please enter exactly one character.")
else:
    # Check the type of the character
    if char.isalpha():
        print("The character is a letter.")
    elif char.isdigit():
        print("The character is a digit.")
    elif char.isspace():
        print("The character is a whitespace.")
    else:
        print("The character is a special character.")