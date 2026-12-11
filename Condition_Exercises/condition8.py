character = input("Enter a character: ")

if character in ['A', 'E', 'I', 'O', 'U', 'a', 'e', 'i', 'o', 'u']:
    print("The character is a vowel.")
elif character.isdigit():
    print("The character is a digit.")
elif character.isalpha():
    print("The character is a consonant.")
else:
    print("The character is a special character.")
