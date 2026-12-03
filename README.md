# Loan Eligibility & EMI Analyzer

## Overview

Loan Eligibility & EMI Analyzer is a Python-based financial analysis tool that evaluates a borrower's loan affordability using income, existing EMI, loan amount, interest rate, tenure, and credit score.

The system calculates EMI, total interest, total repayment, debt-to-income ratio, affordability, eligibility, and risk level. It also provides a financial recommendation and generates a loan analysis report.

## Features

- EMI calculation
- Total repayment calculation
- Total interest calculation
- Debt-to-Income Ratio (DTI)
- Loan eligibility assessment
- Risk classification
- EMI affordability analysis
- Maximum affordable EMI calculation
- Interest burden analysis
- Financial recommendation
- Decision explanation
- Income vs EMI visualization
- Automatic analysis report generation
- Input validation
- 0% interest-rate handling

## Technologies Used

- Python
- Matplotlib
- File Handling
- Conditional Logic
- Functions
- Financial Calculations
- Data Visualization

## Input Parameters

The system accepts:

- Monthly income
- Existing monthly EMI
- Loan amount
- Annual interest rate
- Loan tenure
- Credit score

## Financial Metrics

### EMI

The standard loan EMI formula is used to calculate the monthly repayment amount.

### Debt-to-Income Ratio

DTI measures the borrower's total monthly debt obligations relative to monthly income.

### Risk Assessment

The project uses defined thresholds for:

- Credit score
- DTI ratio
- EMI affordability

to classify the application as Low Risk, Medium Risk, or High Risk.

> Note: These thresholds are project-defined assumptions for demonstration and are not intended to represent the underwriting criteria of any specific bank or financial institution.

## Output

The program provides:

- Monthly EMI
- Total interest
- Total repayment
- DTI ratio
- Loan eligibility
- Risk level
- EMI affordability
- Maximum affordable EMI
- Interest burden
- Financial recommendation

The analysis is also saved as:

`loan_analysis_report.txt`

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt