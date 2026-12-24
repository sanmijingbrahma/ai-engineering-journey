name = input("Enter your name: ")
study_hours = float(input("What is your daily study hours: "))
target_duration = int(input("What is your target duration: "))


# total study hours assuming 26 days per month
total_monthly_study_hours = 26*study_hours

print(f"Name : {name}")
print(f"Current Study Hours : {study_hours}")
print(f"Total Monthly Study Hours : {total_monthly_study_hours}")

print(f"Current Study Hours : {target_duration}")
print(f"Total Monthly Study Hours : {26*target_duration}")

