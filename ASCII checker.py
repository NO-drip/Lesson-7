char = input("Enter 1 character please.")
if type(char) is str and len(char) == 1:
    print ("Valid input!")
else: print ("Invalid input.Please enter only 1 character.")
ascii_value = ord(char)
print(f"Character: {char}")
print(f"Ascii Value: {ascii_value}" )
print ("/nCharacter type: ", end="")
if ascii_value >= 65 and ascii_value <= 90:
    print ("Uppercase letter.")
elif ascii_value >= 97 and ascii_value <= 122:
    print ("Lowercase letter.")
elif ascii_value >= 48 and ascii_value <= 57:
    print ("Digit")
elif ascii_value == 32:
    print ("Space")
else: print ("Special Character.")

