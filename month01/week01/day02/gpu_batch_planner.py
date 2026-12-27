total_sample = int(input("Enter total number of samples : "))
batch_size = int(input("Enter the batch size : "))

if total_sample <= 0 or batch_size <= 0:
    print("Number of Samples and batch size must be greater than 0.")
else:
    full_batches = total_sample // batch_size
    leftover_samples = total_sample % batch_size
    print(f"Full Batches : {full_batches}")
    if leftover_samples > 0:
        print(f"There will be 1 partial final batch of size {leftover_samples}.\nMaking total steps: {full_batches+1}")
    else:
        print(f"Datasets divides evenly with 0 leftover samples.\n Total Steps {full_batches}")
    
    