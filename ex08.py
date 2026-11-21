userChar = input("Enter the character: ")
# input.isdigit()
# input.isalpha()
# input.lower()
if userChar.isdigit():
    print("The character is a digit")

elif userChar.lower() in "aeiou":
    print("The character is a vowel")
elif userChar.isalpha():
    print("The character is a alphabet")
else: 
    print("The character is a special character")
