name = input("Enter your name: ")
study_hours = float(input("What is your daily study hours: "))
target_duration = int(input("What is your target duration(months): "))


# total study hours assuming 26 days per month
total_study_hours = (26*study_hours)*target_duration

print(f"Name : {name}")
print(f"Daily Study Hours : {study_hours}")
print(f"Total Study Hours : {total_study_hours}")


