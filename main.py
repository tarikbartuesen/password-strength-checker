"""
Password Strength Checker
Author: Tarik Bartu Esen
Description:
Checks password strength based on:
- Length
- Uppercase letters
- Lowercase letters
- Digits
- Special characters
"""
print("=== Password Strength Checker ===")
# Get password from user
password = input("Enter your password:")
# Is there a gap or not?
if " " in password:
    print("Password cannot contain spaces!,Try again")
    quit()
# Check password length
password_length = len(password)
score = 0 
if password_length >=8:
    print("Good Password Length")
    score+= 1
else:
    print("Password is too short")
#Check uppercase letters
has_upper = False
for letter in password:
    if letter.isupper():
        has_upper = True
if has_upper:
    print("Contains uppercase letter")
    score+= 1
else:
    print("No uppercase letter found")
# Check lowercase letters
has_lower = False
for letter in password:
    if letter.islower():
        has_lower = True
if has_lower:
    print("Contains lowercase letter")
    score+= 1
else:
    print("No lowercase letter")
# Check digits
has_digit = False
for letter in password:
    if letter.isdigit():
        has_digit = True
if has_digit:
    print("Contains at least one number")
    score+= 1
else:
    print("No number found")
# Check special characters
has_special = False
special_characters = "!@#$%^&*()-_=+[]{};:,.<>?/"
for letter in password:
    if letter in special_characters:
        has_special = True
if has_special:
    print("Contains special character")
    score += 1
else:
    print("No special characters found")
# Calculate password score
if score ==0 :
    print("Very weak")
elif score ==1 :
    print("Weak")
elif score == 2:
    print("Fair")
elif score == 3:
    print("Strong")
else :
    print("Very strong")
# Display result
print("Password length:", password_length)
print("Password Score:", score, "/5")
print("Password accepted.")
