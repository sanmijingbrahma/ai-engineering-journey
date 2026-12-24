# Data Types
model_name = 'llama-e-8b'
context_window = 8192
tempreature = 0.7
is_open_sourse = True


print(f"Model: {model_name} | Type: {type(model_name)}")
print(f"Context: {context_window} | Type: {type(context_window)}")
print(f"Temp: {tempreature} | Type: {type(tempreature)}")
print(f"Open Sourse: {is_open_sourse} | Type: {type(is_open_sourse)}")

half_context = context_window/2
print(f"Half Context: {half_context} | Type: {type(half_context)}")

# User Inputs
raw_age = input("Enter Your age: ")
print(f"You entered: {raw_age}(type: {type(raw_age)})")

next_year_age = int(raw_age) + 1
print(f"Next year you will be: {next_year_age}")