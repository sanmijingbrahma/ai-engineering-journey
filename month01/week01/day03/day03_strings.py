# String Indexing and Slicing
filename = "model_weights_v2.onnx"

print(f"First Char : {filename[0]}")
print(f"Last Char : {filename[-1]}")
print(f"Extension (last 5 chars): {filename[-5:]}")
print(f"Prefix (first 5 chars) : {filename[:5]}")
print(f"Reversed : {filename[::-1]}")
print(f"Length : {len(filename)}")


# String Methods

raw_prompt = "      Explain     Transformers in simple terms!   "

# Wrong Way
raw_prompt.strip()
print(f"Still Messy: '{raw_prompt}'")

# Correct Way
clean_prompt = raw_prompt.strip().lower()
word_count = len(clean_prompt.split())

print(f"Cleaned: '{clean_prompt}'")
print(f"Word count: {word_count}")
print(f"Mentions transformers? {'transformer' in clean_prompt}")