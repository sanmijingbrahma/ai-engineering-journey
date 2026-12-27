base_bill = float(input("Enter the bill amount: "))
tax_percent = float(input("Enter the tax percent: "))
num_people = int(input("Enter number of people: "))

if base_bill <= 0:
    print("Invalid Bill: Bill can not be 0.")
elif tax_percent < 0:
    print("Invalid Tax: Tax can be 0, but not negative.")
elif num_people <= 0:
    print("Number of people must be at least 1.")
else:
    tax_amount = base_bill * (tax_percent / 100)
    total_bill = base_bill + tax_amount
    per_person_share = total_bill / num_people
    print(15*"-"+ "RECEIPT" + 15*"-")
    print(f"Base Bill : ${base_bill}")
    print(f"Tax Percentage : {tax_percent}%")
    print(f"Tax Amount: ${tax_amount}")
    print(f"Total Bill : ${total_bill}")
    print(f"Number of People: {num_people}")
    print(f"Per Person Share: ${per_person_share:.2f}")