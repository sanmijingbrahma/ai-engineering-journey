annual_income = float(input("Enter the annual income : "))

if annual_income < 0:
    print(f"Invalid: Income must be greater than 0.")

else:

    if annual_income > 0 and annual_income <= 3_00_000:
        tax_payable = 0
    elif annual_income <= 7_00_000:
        tax_payable = annual_income * (0.05 * (annual_income - 3_00_000))
    elif annual_income <= 10_00_000:
        tax_payable = annual_income * (0.1 * (annual_income - 7_00_000))
    elif annual_income > 10_00_000:
        tax_payable = annual_income * (0.15 * (annual_income - 10_00_000))

    net_income = annual_income - tax_payable
    if annual_income == 0:
        effective_tax_rate = 0
    effective_tax_rate = (tax_payable / annual_income) * 100

print(f"Annual Income: {annual_income:.2f}")
print(f"Tax Payable: {tax_payable:.2f}")
print(f"Net Income: {net_income:.2f}")
print(f"Effective Tax Rate: {effective_tax_rate:.2f}")
