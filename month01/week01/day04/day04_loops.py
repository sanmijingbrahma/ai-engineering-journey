# Loops

## While Loop

attempts = 0
max_attempts = 3

while attempts < max_attempts:
    code = input("Enter access code (hint: ai2026): ").strip()
    attempts +=1

    if code == "ai2026":
        print(f"Access Granted on attempt {attempts}")
        break

    remaining = max_attempts - attempts
    print(f"Wrong Code: Attemps left: {remaining}")

## For Loop

### Counting with range(start, stop)

total = 0
for step in range(1,6):
    total+=step
    print(f"Steps {step} -> Running Total: {total}")

### Inspecting every char of string

sample = "GPT-4o!"
digit_count = 0

for ch in sample:
    if ch.isdigit():
        digit_count+=1

print(f"Digits found in '{sample}':{digit_count}")


## Error Handling
while True:
    raw = input("Enter a positive batch size: ").strip()
    try:
        batch_size = int(raw)
    except ValueError:
        print("Invalid input: please enter a whole number (e.g., 32)")
        continue

    if batch_size <= 0:
        print("Batch size must be greater than 0.")
        continue

    break
print(f"Confirmed valid batch size: {batch_size}")
