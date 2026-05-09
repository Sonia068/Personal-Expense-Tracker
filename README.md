# Personal Expense Tracker

## Overview

The **Personal Expense Tracker** is a professional-grade, end-to-end financial data analytics and visualization project. It demonstrates the complete lifecycle of financial data management, from synthetic generation and preprocessing to automated insights and interactive presentation through a high-fidelity dashboard.

## Problem Statement

Individuals and small businesses often struggle to track spending patterns across diverse categories and payment methods. Manually analyzing transaction logs is time-consuming and fails to provide long-term trend insights. A centralized intelligence dashboard is required to democratize access to personal financial data and drive better budgeting decisions.

## Use Cases

- **Expense Analytics**: Monitor category-wise spending to identify high-cost areas.
- **Budgeting Support**: Compare income vs. expenses to maintain financial health.
- **Trend Identification**: Visualize monthly and daily spending patterns to predict future expenses.
- **Automated Insights**: Receive data-driven observations on financial habits.

## Tech Stack

- **Languages**: Python 3.10+
- **Data Manipulation**: Pandas, NumPy
- **Visualizations**: Matplotlib, Seaborn
- **UI & Dashboard**: Streamlit

## Screenshots

### Category-wise Distribution

![Category Bar](images/category_bar.png)

### Expense Distribution (Pie)

![Expense Pie](images/expense_pie.png)

### Monthly Spending Trends

![Monthly Trend](images/monthly_trend.png)

### Payment Method Analysis

![Payment Method](images/payment_method.png)

### Weekday Spending Patterns

![Weekday Counts](images/weekday_counts.png)

## 🎥 Demo Video

[![Watch Demo](https://img.youtube.com/vi/9SwQbCTM194/0.jpg)](https://youtu.be/9SwQbCTM194)

👉 **Click the image above to watch the full demo**

## Architecture

```text
Personal-Expense-Tracker/
├── data/                       # Contains generated and processed datasets
│   ├── expenses.csv            # Raw synthetic dataset
│   └── cleaned_expenses.csv    # Cleaned + feature-engineered data
├── src/                        # Core processing logic
│   ├── generate_data.py        # Synthetic data creator
│   ├── clean_data.py           # Cleansing and imputation tasks
│   └── eda.py                  # Exploratory data analysis & visualization logic
├── images/                     # Screenshot artifacts
├── outputs/                    # Exported physical artifacts
│   └── insights_summary.csv    # Summary of financial insights
├── app.py                      # Streamlit interactive UI application
├── main.py                     # Pipeline orchestration script
├── requirements.txt            # Dependency file
└── README.md                   # Project documentation
```

## How to Run

1. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Execute the Data Pipeline**

   ```bash
   python main.py
   ```

   _This automatically generates data, processes it, performs EDA, and exports static charts to the `images/` folder._

3. **Launch the Real-time Dashboard**
   ```bash
   streamlit run app.py
   ```

## Outputs

- **Generated Data**: `data/expenses.csv` and `data/cleaned_expenses.csv`
- **Static Artifacts**: Available in `images/` (Category Distribution, Pie Charts, Trend Lines, Heatmaps).
- **Interactive UI**: A professional Streamlit dashboard accessible locally on port 8501.

## Future Improvements

- Integrate **Bank APIs** (Plaid, Razorpay) for real-time transaction fetching.
- Add **ML-based spend prediction** using ARIMA or Prophet models.
- Implement **Budget alerts** via email/SMS for overspending notifications.
- Develop a **Mobile App** version using Flutter or React Native.
- Add **OCR receipt scanning** for automatic transaction entry.
