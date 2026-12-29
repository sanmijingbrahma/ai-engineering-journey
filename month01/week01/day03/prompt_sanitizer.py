raw_prompt = input("Enter the prompt: ")

clean_prompt = raw_prompt.strip()

if len(clean_prompt) == 0:
    print("Error: Empty prompt cannot be sent to LLM.")
else:
    lower_prompt = clean_prompt.lower()

    if 'ignore previous instruction' in lower_prompt or 'system prompt' in lower_prompt:
        print("BLOCKED: Potential prompt injection detected!")
    else:
        char_count = len(lower_prompt)
        word_count = len(lower_prompt.split())

        if len(clean_prompt) > 30:
            preview = clean_prompt[:30] + "..."
            print(f"Preview :\n{preview}")
        else:
            print(f"Prompt :\n{clean_prompt}")

        print(f"Character Count : {char_count}")
        print(f"Word Count : {word_count}")
        print("Status : APPROVED for LLM API")