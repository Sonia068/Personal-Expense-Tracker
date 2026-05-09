

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_theme(style="whitegrid", palette="Set2")
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)

def load():
    return pd.read_csv("data/cleaned_expenses.csv", parse_dates=["Date"])

def plot_category_bar(df):
    expenses = df[df["Type"] == "Expense"]
    cat = expenses.groupby("Category")["Amount"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(12, 5))
    sns.barplot(x=cat.index, y=cat.values, ax=ax, palette="Set2")
    ax.set_title("Total Expense by Category", fontsize=14, fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Spent (₹)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("images/category_bar.png", dpi=150)
    plt.close()
    print("Saved: images/category_bar.png")

def plot_pie(df):
    expenses = df[df["Type"] == "Expense"]
    cat = expenses.groupby("Category")["Amount"].sum()
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(cat, labels=cat.index, autopct="%1.1f%%", startangle=140,
           colors=sns.color_palette("Set2", len(cat)))
    ax.set_title("Expense Distribution by Category", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig("images/expense_pie.png", dpi=150)
    plt.close()
    print(" Saved: images/expense_pie.png")

def plot_monthly_trend(df):
    monthly_exp = df[df["Type"]=="Expense"].groupby("Month_Num")["Amount"].sum()
    monthly_inc = df[df["Type"]=="Income"].groupby("Month_Num")["Amount"].sum()
    fig, ax = plt.subplots(figsize=(12, 5))
    monthly_exp.plot(ax=ax, marker="o", label="Expense", color="#e74c3c")
    monthly_inc.plot(ax=ax, marker="o", label="Income", color="#2ecc71")
    ax.set_title("Monthly Income vs Expense Trend", fontsize=14, fontweight="bold")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount (₹)")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(["Jan","Feb","Mar","Apr","May","Jun",
                         "Jul","Aug","Sep","Oct","Nov","Dec"])
    ax.legend()
    plt.tight_layout()
    plt.savefig("images/monthly_trend.png", dpi=150)
    plt.close()
    print(" Saved: images/monthly_trend.png")

def plot_weekday(df):
    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.countplot(x="Weekday", data=df[df["Type"]=="Expense"], order=order,
                  palette="coolwarm", ax=ax)
    ax.set_title("Expense Transactions by Weekday", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig("images/weekday_counts.png", dpi=150)
    plt.close()
    print("Saved: images/weekday_counts.png")

def plot_payment_method(df):
    pm = df[df["Type"]=="Expense"]["Payment_Method"].value_counts()
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.barplot(x=pm.index, y=pm.values, ax=ax, palette="muted")
    ax.set_title("Expense by Payment Method", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig("images/payment_method.png", dpi=150)
    plt.close()
    print(" Saved: images/payment_method.png")

def generate_insights(df):
    expenses = df[df["Type"] == "Expense"]
    income = df[df["Type"] == "Income"]

    total_exp = expenses["Amount"].sum()
    total_inc = income["Amount"].sum()
    savings = total_inc - total_exp
    savings_rate = (savings / total_inc * 100) if total_inc > 0 else 0

    top_cat = expenses.groupby("Category")["Amount"].sum().idxmax()
    top_cat_amt = expenses.groupby("Category")["Amount"].sum().max()

    avg_monthly_exp = expenses.groupby("Month_Num")["Amount"].sum().mean()
    max_month = expenses.groupby("Month_Num")["Amount"].sum().idxmax()

    insights = {
        "Total Expenses (₹)": f"₹{total_exp:,.2f}",
        "Total Income (₹)": f"₹{total_inc:,.2f}",
        "Net Savings (₹)": f"₹{savings:,.2f}",
        "Savings Rate (%)": f"{savings_rate:.1f}%",
        "Top Spending Category": f"{top_cat} (₹{top_cat_amt:,.2f})",
        "Avg Monthly Expense": f"₹{avg_monthly_exp:,.2f}",
        "Highest Expense Month": str(max_month),
        "Total Transactions": len(df),
        "Expense Transactions": len(expenses),
    }

    print("\nKEY INSIGHTS:")
    for k, v in insights.items():
        print(f"  {k}: {v}")

    pd.Series(insights).to_csv("outputs/insights_summary.csv", header=["Value"])
    print("\nSaved → outputs/insights_summary.csv")
    return insights

if __name__ == "__main__":
    df = load()
    plot_category_bar(df)
    plot_pie(df)
    plot_monthly_trend(df)
    plot_weekday(df)
    plot_payment_method(df)
    generate_insights(df)
    print("\n EDA complete! Check images/ and outputs/ folders.")
