
# Arithmetic Operators
total_samples = 100
batch_size = 32

exact_batches = total_samples / batch_size
full_batches = total_samples // batch_size
leftover_samples = total_samples % batch_size
squared = 4**2

print(f"Exact: {exact_batches:.2f}")
print(f"Full: {full_batches}")
print(f"Leftover samples: {leftover_samples}")
print(f"4 Squared: {squared}")

# Comparision and Logical Operators

confidence = 0.85
is_flagged = False
tokens_used = 450

is_high_confidence = confidence>=0.85
is_safe_to_publish = is_high_confidence and (not is_flagged) and (tokens_used<=1000)

print(f"High confidence? {is_high_confidence}")
print(f"Safe to Publish? {is_safe_to_publish}")


# Conditional Branching
score = float(input("Enger RAG similarity score (0.0 to 1.0): "))
if score < 0.0 or score >1.0:
    print("Invalid score! Must be between 0.0 and 1.0.")
elif score >=0.80:
    print("Decision: High match - generate grounded answer.")
elif score >=0.50:
    print("Decision: Weak match - retrieve more context or warn user.")
else:
    print("Decision: No relevant match - refuse to answer (prevent hallucination).")
    