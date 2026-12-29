principal_amount = float(input("Enter the principal amount: "))
annual_interest_rate = float(input("Enter the interest rate: "))/100
compound_per_year = int(input("Enter annual Compounding Times: "))
years = float(input("Enter the number of years: "))


if principal_amount <= 0:
    print("Principal amount must be 0.")

elif annual_interest_rate < 0:
    print("Interest Rate can not be negative.")

elif compound_per_year <= 0:
    print("Compound must be greater than 0")

elif years <= 0:
    print("Year must at least be 1")

else:
    final_amount = principal_amount*(1+(annual_interest_rate/compound_per_year))**(compound_per_year*years)

    print(f"Final Amount (A) : {final_amount:.2f}")
    print(f"Total Interest earned: {final_amount-principal_amount:.2f}")


