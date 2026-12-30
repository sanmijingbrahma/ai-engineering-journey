password = input("Enter your password: ")

if " " in password:
    print("Invalid Character: Password can not have whitespaces.")
else:
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        if ch.islower():
            has_lower = True
        if ch.isdigit():
            has_digit = True
        if not ch.isalnum():
            has_special = True

    if len(password) < 8:
        print("WEAK: Password length must be greater than 8")
    elif has_upper and has_lower and has_special and has_digit and len(password)>=12:
        print("STRONG Password.")
    else:
        print("MODERATE Pasword.\n")
        if not has_upper:
            print("Missing: uppercase letter")
        if not has_lower:
            print("Missing: lowercase letter")
        if not has_digit:
            print("Missing: Digits ")
        if not has_special:
            print("Missing: Special Characters")
