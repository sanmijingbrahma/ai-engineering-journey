password = input("Enter your password: ")

if " " in password:
    print("Invalid: Password can not contain spaces.")
elif len(password) < 8:
    print("Weak: Password must be at least 8 characters.")
elif password.isalpha() or password.isdigit():
    print("Moderate: Mix letters and numbers/symbols for a stronger password.")
else:
    if len(password) >= 12:
        print("Strong Password!")
    else:
        print("Good password (12+ characters recommended for maximum security).")
        