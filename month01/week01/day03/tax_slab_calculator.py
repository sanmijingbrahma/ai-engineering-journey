annual_income = float(input("Enter the annual income : "))

if annual_income > 0 and annual_income <= 3_00_000:
    tax_payable = 0
elif 3_00_001 < annual_income <= 7_00_000:
    tax_payable = annual_income * (5 / 100)
elif 7_00_000 < annual_income <= 10_00_000:
    tax_payable = annual_income * (10 / 100)
elif annual_income > 10_00_000:
    tax_payable = annual_income * (15 / 100)
else:
    print("Invalid Income, It must be greater then 0")

net_income = annual_income - tax_payable
effective_tax_rate = (tax_payable / annual_income) * 100

print(f"Annual Income: {annual_income}")
print(f"Tax Payable: {tax_payable}")
print(f"Net Income: {net_income}")
print(f"Effective Tax Rate: {effective_tax_rate}")
