import matplotlib.pyplot as plt


# ==========================================
# LOAN ELIGIBILITY & EMI ANALYZER
# ==========================================


# ==========================================
# Step 2: Take Loan Details as Input
# ==========================================

income = float(input("Enter your monthly income: "))
existing_emi = float(input("Enter your existing monthly EMI: "))
loan_amount = float(input("Enter the loan amount: "))
interest_rate = float(input("Enter annual interest rate (%): "))
tenure_years = int(input("Enter loan tenure (years): "))
credit_score = int(input("Enter your credit score: "))


# ==========================================
# Step 13: Input Validation
# ==========================================

if income <= 0:
    print("Invalid income. Income must be greater than 0.")
    exit()

if existing_emi < 0:
    print("Invalid existing EMI.")
    exit()

if loan_amount <= 0:
    print("Invalid loan amount. Loan amount must be greater than 0.")
    exit()

if interest_rate < 0:
    print("Invalid interest rate.")
    exit()

if tenure_years <= 0:
    print("Invalid tenure. Tenure must be greater than 0.")
    exit()

if credit_score < 300 or credit_score > 900:
    print("Invalid credit score. Credit score must be between 300 and 900.")
    exit()


# ==========================================
# Step 11 & 12: EMI Calculation Function
# ==========================================

def calculate_emi(loan_amount, interest_rate, tenure_years):

    months = tenure_years * 12

    # If interest rate is 0%
    if interest_rate == 0:

        emi = loan_amount / months

    else:

        monthly_rate = interest_rate / (12 * 100)

        emi = (
            loan_amount
            * monthly_rate
            * (1 + monthly_rate) ** months
        ) / (
            (1 + monthly_rate) ** months - 1
        )

    return emi


# ==========================================
# Step 3: Calculate EMI
# ==========================================

months = tenure_years * 12

emi = calculate_emi(
    loan_amount,
    interest_rate,
    tenure_years
)


# ==========================================
# Display Loan Details
# ==========================================

print("\n--- Loan Details ---")

print("Monthly Income:", income)
print("Existing EMI:", existing_emi)
print("Loan Amount:", loan_amount)
print("Interest Rate:", interest_rate, "%")
print("Tenure:", tenure_years, "years")
print("Credit Score:", credit_score)


# ==========================================
# Step 3: EMI Analysis
# ==========================================

print("\n--- EMI Analysis ---")

print("Monthly EMI:", round(emi, 2))


# ==========================================
# Step 4: Total Repayment & Interest
# ==========================================

total_repayment = emi * months

total_interest = total_repayment - loan_amount


print("\n--- Repayment Analysis ---")

print("Total Repayment:", round(total_repayment, 2))
print("Total Interest:", round(total_interest, 2))


# ==========================================
# Step 5: Debt-to-Income Ratio
# ==========================================

dti = ((existing_emi + emi) / income) * 100


print("\n--- Debt-to-Income Analysis ---")

print("Debt-to-Income Ratio:", round(dti, 2), "%")


# ==========================================
# Step 6 & 7: Loan Eligibility
# ==========================================

reasons = []


if credit_score < 700:

    reasons.append("Credit score is below 700")


if dti > 40:

    reasons.append("Debt-to-Income Ratio is above 40%")


if income < 25000:

    reasons.append("Monthly income is below ₹25,000")


if len(reasons) == 0:

    eligibility = "Eligible"

else:

    eligibility = "Not Eligible"


print("\n--- Loan Eligibility ---")

print("Loan Status:", eligibility)


if eligibility == "Not Eligible":

    print("Reasons:")

    for reason in reasons:

        print("-", reason)

else:

    print("All eligibility conditions are satisfied.")


# ==========================================
# Step 8: Risk Classification
# ==========================================

if dti <= 30 and credit_score >= 750:

    risk = "Low Risk"

elif dti <= 40 and credit_score >= 700:

    risk = "Medium Risk"

else:

    risk = "High Risk"


print("\n--- Risk Assessment ---")

print("Risk Level:", risk)


# ==========================================
# Step 9: EMI Affordability
# ==========================================

emi_ratio = (emi / income) * 100


if emi_ratio <= 30:

    emi_status = "Affordable"

else:

    emi_status = "High EMI Burden"


print("\n--- EMI Affordability ---")

print("EMI-to-Income Ratio:", round(emi_ratio, 2), "%")

print("EMI Status:", emi_status)


# ==========================================
# Step 10: Final Financial Summary
# ==========================================

print("\n==============================")
print("       FINAL LOAN SUMMARY")
print("==============================")


print("Loan Amount: ₹", round(loan_amount, 2))

print("Monthly EMI: ₹", round(emi, 2))

print("Total Interest: ₹", round(total_interest, 2))

print("Total Repayment: ₹", round(total_repayment, 2))

print("DTI Ratio:", round(dti, 2), "%")

print("Credit Score:", credit_score)

print("Loan Status:", eligibility)

print("Risk Level:", risk)

print("EMI Status:", emi_status)


print("==============================")


# ==========================================
# Step 14: Financial Recommendation
# ==========================================

if eligibility == "Eligible" and risk == "Low Risk":

    recommendation = "Loan appears financially manageable."

elif eligibility == "Eligible" and risk == "Medium Risk":

    recommendation = (
        "Loan is eligible, but the borrower should "
        "review the repayment burden."
    )

else:

    recommendation = (
        "Consider reducing the loan amount or existing "
        "debt before applying."
    )


print("\n--- Financial Recommendation ---")

print(recommendation)


# ==========================================
# Step 15: Income vs EMI Visualization
# ==========================================

remaining_income = income - existing_emi - emi


categories = [
    "Income",
    "Existing EMI",
    "New EMI",
    "Remaining Income"
]


values = [
    income,
    existing_emi,
    emi,
    remaining_income
]


plt.figure(figsize=(8, 5))

plt.bar(categories, values)

plt.title("Monthly Income and EMI Analysis")

plt.xlabel("Financial Components")

plt.ylabel("Amount (₹)")

plt.tight_layout()

plt.show()


# ==========================================
# Step 16: Maximum Affordable EMI
# ==========================================

max_affordable_emi = (income * 0.30) - existing_emi


print("\n--- Maximum Affordable EMI ---")


if max_affordable_emi > 0:

    print(
        "Maximum Affordable New EMI: ₹",
        round(max_affordable_emi, 2)
    )

else:

    print(
        "No additional EMI is affordable based on "
        "current income and existing EMI."
    )


# ==========================================
# Step 17: Decision Explanation
# ==========================================

print("\n--- Decision Explanation ---")


if eligibility == "Eligible":

    print(
        "The borrower meets the project's "
        "eligibility conditions."
    )

    if credit_score >= 750:

        print("✓ Strong credit score")

    else:

        print(
            "✓ Credit score meets the minimum requirement"
        )

    if dti <= 30:

        print("✓ Low debt-to-income ratio")

    else:

        print(
            "✓ Debt-to-income ratio is within "
            "the allowed limit"
        )

    if emi_status == "Affordable":

        print(
            "✓ New EMI is within the affordability limit"
        )

    else:

        print(
            "⚠ New EMI creates a higher monthly burden"
        )

else:

    print(
        "The borrower does not meet the project's "
        "eligibility conditions."
    )

    for reason in reasons:

        print("✗", reason)


# ==========================================
# Step 19: Interest Burden Analysis
# ==========================================

interest_burden = (
    total_interest / total_repayment
) * 100


print("\n--- Interest Burden Analysis ---")

print(
    "Interest as % of Total Repayment:",
    round(interest_burden, 2),
    "%"
)


# ==========================================
# Step 18: Save Analysis Report
# ==========================================

with open(
    "loan_analysis_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(
        "LOAN ELIGIBILITY & EMI ANALYSIS\n"
    )

    file.write(
        "===============================\n\n"
    )

    file.write(
        f"Monthly Income: ₹{income:.2f}\n"
    )

    file.write(
        f"Existing EMI: ₹{existing_emi:.2f}\n"
    )

    file.write(
        f"Loan Amount: ₹{loan_amount:.2f}\n"
    )

    file.write(
        f"Interest Rate: {interest_rate}%\n"
    )

    file.write(
        f"Loan Tenure: {tenure_years} years\n"
    )

    file.write(
        f"Credit Score: {credit_score}\n\n"
    )

    file.write(
        f"Monthly EMI: ₹{emi:.2f}\n"
    )

    file.write(
        f"Total Interest: ₹{total_interest:.2f}\n"
    )

    file.write(
        f"Total Repayment: ₹{total_repayment:.2f}\n"
    )

    file.write(
        f"Interest Burden: {interest_burden:.2f}%\n"
    )

    file.write(
        f"DTI Ratio: {dti:.2f}%\n\n"
    )

    file.write(
        f"Loan Status: {eligibility}\n"
    )

    file.write(
        f"Risk Level: {risk}\n"
    )

    file.write(
        f"EMI Status: {emi_status}\n"
    )

    file.write(
        f"Recommendation: {recommendation}\n\n"
    )

    file.write(
        f"Maximum Affordable EMI: "
        f"₹{max_affordable_emi:.2f}\n"
    )


print(
    "\nAnalysis report saved as: "
    "loan_analysis_report.txt"
)