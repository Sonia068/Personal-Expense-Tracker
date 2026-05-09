"""
Expense Tracker App - Data Cleaning & Preprocessing
Cleans raw expense data and engineers new features
"""

import pandas as pd
import numpy as np
import os

def clean_data(filepath="data/expenses.csv"):
    print(" Loading raw data...")
    df = pd.read_csv(filepath)

    print(f"Raw shape: {df.shape}")
    print(f" Missing values:\n{df.isnull().sum()}\n")

    # Remove duplicates
    df = df.drop_duplicates()

    # Drop rows with missing critical fields
    df = df.dropna(subset=["Date", "Amount", "Category", "Type"])

    # Convert types
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    # Standardize text fields
    df["Category"] = df["Category"].astype(str).str.strip().str.title()
    df["Type"] = df["Type"].astype(str).str.strip().str.title()
    df["Payment_Method"] = df["Payment_Method"].astype(str).str.strip().str.title()

    # Feature engineering
    df["Month"] = df["Date"].dt.month_name()
    df["Month_Num"] = df["Date"].dt.month
    df["Day"] = df["Date"].dt.day
    df["Weekday"] = df["Date"].dt.day_name()
    df["Quarter"] = df["Date"].dt.quarter.map({1:"Q1",2:"Q2",3:"Q3",4:"Q4"})
    df["Week"] = df["Date"].dt.isocalendar().week.astype(int)
    df["Year"] = df["Date"].dt.year

    # Drop any rows with NaT dates
    df = df.dropna(subset=["Date"])
    df = df.reset_index(drop=True)

    print(f" Cleaned shape: {df.shape}")
    print(df.dtypes)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/cleaned_expenses.csv", index=False)
    print("\n Saved → data/cleaned_expenses.csv")
    return df

if __name__ == "__main__":
    df = clean_data()
    print("\n Sample:")
    print(df.head())
