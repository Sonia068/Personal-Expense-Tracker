

import pandas as pd
import numpy as np
import os

np.random.seed(42)

CATEGORIES = {
    "Food": (800, 300),
    "Transport": (500, 200),
    "Rent": (12000, 500),
    "Entertainment": (600, 250),
    "Shopping": (1500, 600),
    "Health": (400, 200),
    "Education": (2000, 800),
    "Utilities": (1200, 300),
    "Travel": (3000, 1500),
    "Miscellaneous": (300, 150),
}

PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Cash", "Net Banking"]
INCOME_SOURCES = ["Salary", "Freelance", "Investment", "Part-time Job"]

def generate_expenses(n=300):
    dates = pd.date_range(start="2024-01-01", end="2024-12-31", periods=n)
    dates = sorted(np.random.choice(dates, n, replace=False))

    records = []
    for date in dates:
        category = np.random.choice(list(CATEGORIES.keys()))
        mean, std = CATEGORIES[category]
        amount = max(50, round(np.random.normal(mean, std), 2))
        records.append({
            "Date": pd.Timestamp(date).strftime("%Y-%m-%d"),
            "Category": category,
            "Description": f"{category} expense",
            "Amount": amount,
            "Payment_Method": np.random.choice(PAYMENT_METHODS),
            "Type": "Expense"
        })

    return pd.DataFrame(records)

def generate_income(n=24):
    records = []
    for month in range(1, 13):
        for _ in range(2):
            day = np.random.randint(1, 28)
            source = np.random.choice(INCOME_SOURCES)
            if source == "Salary":
                amount = round(np.random.normal(60000, 5000), 2)
            else:
                amount = round(np.random.normal(15000, 5000), 2)
            records.append({
                "Date": f"2024-{month:02d}-{day:02d}",
                "Category": source,
                "Description": f"{source} credit",
                "Amount": max(5000, amount),
                "Payment_Method": "Bank Transfer",
                "Type": "Income"
            })
    return pd.DataFrame(records)

if __name__ == "__main__":
    expenses = generate_expenses(300)
    income = generate_income(24)
    df = pd.concat([expenses, income], ignore_index=True)
    df = df.sort_values("Date").reset_index(drop=True)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/expenses.csv", index=False)
    print(f"Generated {len(df)} records → data/expenses.csv")
    print(df.head(10))
