
while True:
    response = input("Enter a response (or 'quit') : ").strip()

    if response.lower() == "quit":
        break

    vowels = 0
    consonants = 0
    digits = 0
    spaces = 0
    others = 0

    if response == "":
        print("Invalid Value: Response can not only be whitespaces or Empty.")
        continue

    for ch in response:
        if ch.isalpha() and ch.lower() in "aeiou":
            vowels += 1
        elif ch.isalpha() and ch.lower() not in "aeiou":
            consonants += 1
        elif ch.isdigit():
            digits += 1
        elif ch == " ":
            spaces += 1
        else:
            others += 1

    print(f"Vowel Count : { vowels}")
    print(f"Consonants Count: {consonants}")
    print(f"Digit Count: {digits}")
    print(f"Spaces Count: {spaces}")
    print(f"Special Char Count : {others}")
    if (vowels + consonants+ digits + spaces + others ) == len(response):
        print("VERIFIED.")
        print(f"Alpha Ration : {((vowels + consonants) / len(response))*100:.1f}%\n")