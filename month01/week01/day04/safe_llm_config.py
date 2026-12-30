while True:
    tempreture_raw = input("Enter Tempreature: ")

    try:
        tempreture = float(tempreture_raw)

    except ValueError:
        print("Invalid Input: Tempreture must be float and max token must be int. ")
        continue

    if not 0.0 <= tempreture <= 2.0:
        print("Out of Range: Tempreture must be in interval [0.0 , 2.0]")
        continue
    break


attempts = 0
max_attempts = 3
flag = False
while attempts < max_attempts:
    max_tokens_raw = input("Max Tokens: ")
    attempts += 1

    try:
        max_tokens = int(max_tokens_raw)

    except ValueError:
        print("Invalid Input: Token Must be int.\n")
        continue

    if not 1 <= max_tokens <= 4096:
        print("Out or Range: Max token must be in interval [1,4096]\n")
        continue
    flag = True
    break

if flag:
    print("Confuguration Successfull: \n")
    print(f"Tempreture: {tempreture:.2f}")
    print(f"Max Tokens: {max_tokens}")
else:
    print("Configuration aborted: too many invalid attempts.")
