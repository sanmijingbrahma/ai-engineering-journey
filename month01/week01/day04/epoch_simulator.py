while True:
    initial_loss_raw = input("Enter Inital loss: ")

    try:
        initial_loss = float(initial_loss_raw)
    except ValueError:
        print("ValueError: It Must be Float.")
        continue

    if initial_loss <= 0:
        print("Invalid Value: Must be greater than 0.")
        continue
    break


while True:
    decay_rate_raw = input("Enter Decay Rate: ")

    try:
        decay_rate = float(decay_rate_raw)
    except ValueError:
        print("ValueError: It Must be Float.")
        continue

    if 0.0 < decay_rate < 0:
        print("Invalid Value: Must be in interval (0.0,1.0).")
        continue
    break


while True:
    target_loss_raw = input("Enter Target loss: ")

    try:
        target_loss = float(target_loss_raw)
    except ValueError:
        print("ValueError: It Must be Float.")
        continue

    if target_loss < 0 or target_loss > initial_loss:
        print("Invalid Value: It must be in between 0 and initial loss.")
        continue
    break

while True:
    max_epochs_raw = input("Enter Target loss: ")

    try:
        max_epochs = int(max_epochs_raw)
    except ValueError:
        print("ValueError: It Must be int.")
        continue

    if max_epochs < 1:
        print("Invalid Value: greater than or equal to 1.")
        continue
    break


# Training
target_reached = False
epoch_count = 0
current_loss = initial_loss
for i in range(1,max_epochs+1):
    current_loss = current_loss*decay_rate
    print(f"Epoch {i:02d}/{max_epochs}  |  Loss: {current_loss:.2f}")
    epoch_count += 1
    if current_loss <= target_loss:
        print("Eearly Stopping: Achived the target loss.")
        print("Training has been stopped.")
        target_reached = True
        break

print("Final Summary:\n")
print(f"Inital Loss: {initial_loss}")
print(f"Decay rate: {decay_rate}")
print(f"Target Loss: {target_loss}")
print(f"Max Epochs: {max_epochs}")
print(f"Actual Epoch Run: {epoch_count}")
print(f"Final Loss: {current_loss:.4f}")
if target_reached:
    print("Target loss was reached")
else:
    print("Target loss was not reached")

