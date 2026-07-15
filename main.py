print("=== Password Strength Checker ===")
password = input("Enter your password:")
password_length = len(password)
if password_length >=8:
    print("Good Password Length")
else:
    print("Password is too short")


print("Your password is:",password)
print("Password length: ",len(password))
