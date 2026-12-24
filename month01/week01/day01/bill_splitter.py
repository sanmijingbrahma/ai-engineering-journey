bill_amount = float(input("Enter bill amount : "))
tip_percentage = float(input("What is the tip percentage: "))
number_of_people = int(input("Enter number of people: "))

tip_amount = bill_amount*(tip_percentage/100)
total_bill = bill_amount+tip_amount

per_person_amount = total_bill/number_of_people


print(f"Bill Amount : {bill_amount}")
print(f"Tip Amount : {tip_amount}")
print(f"Total Bill : {total_bill}")
print(f"Per Person Amount: {per_person_amount:.2f}")