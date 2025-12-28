# Name: ONUOHA CHRISTIAN
# Matric Number: BU24SEN1085
# Method 2: Data–Driven Federal Income Tax Calculator (2009 Rates)

# Tax brackets stored in a dictionary for each filing status:
# 0 – Single
# 1 – Married Filing Jointly or Qualifying Widow(er)
# 2 – Married Filing Separately
# 3 – Head of Household

brackets = {
    0: [(8350, 0.10), (33950, 0.15), (82250, 0.25), (171550, 0.28), (372950, 0.33), (float('inf'), 0.35)],
    1: [(16700, 0.10), (67900, 0.15), (137050, 0.25), (208850, 0.28), (372950, 0.33), (float('inf'), 0.35)],
    2: [(8350, 0.10), (33950, 0.15), (68525, 0.25), (104425, 0.28), (186475, 0.33), (float('inf'), 0.35)],
    3: [(11950, 0.10), (45500, 0.15), (117450, 0.25), (190200, 0.28), (372950, 0.33), (float('inf'), 0.35)]
}


def calculate_tax(status, income):
    tax = 0
    previous_limit = 0

    for limit, rate in brackets[status]:
        if income > limit:
            tax += (limit - previous_limit) * rate
            previous_limit = limit
        else:
            tax += (income - previous_limit) * rate
            break

    return tax


# ---- Main Program ----
print("Enter filing status:")
print("0 – Single")
print("1 – Married Filing Jointly or Qualifying Widow(er)")
print("2 – Married Filing Separately")
print("3 – Head of Household")

status = int(input("Status: "))
income = float(input("Taxable income: $"))

tax_amount = calculate_tax(status, income)
print("\nYour calculated tax is: $", tax_amount)
