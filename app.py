"""
╔══════════════════════════════════════════════════════════════╗
║        💰 Expense Tracker App — Dynamic Streamlit Dashboard  ║
║        Built for Data Science / FinTech Portfolio            ║
╚══════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import os
import io
from datetime import datetime, date

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="💰 Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #0e1117; }
    .metric-card {
        background: linear-gradient(135deg, #1e2130, #252d3a);
        border-radius: 12px;
        padding: 18px 22px;
        border-left: 4px solid;
        margin-bottom: 10px;
    }
    .metric-card.green  { border-color: #2ecc71; }
    .metric-card.red    { border-color: #e74c3c; }
    .metric-card.blue   { border-color: #3498db; }
    .metric-card.orange { border-color: #f39c12; }
    .metric-card h3 { margin: 0; font-size: 13px; color: #aab; }
    .metric-card h1 { margin: 4px 0 0; font-size: 26px; color: #fff; }
    .section-title {
        font-size: 20px;
        font-weight: 700;
        color: #e0e0e0;
        border-bottom: 2px solid #2ecc71;
        padding-bottom: 6px;
        margin: 24px 0 16px;
    }
    .insight-box {
        background: #1e2130;
        border-radius: 10px;
        padding: 14px 18px;
        margin: 8px 0;
        border-left: 3px solid #f39c12;
        color: #ddd;
        font-size: 14px;
    }
    .stDataFrame { border-radius: 10px; overflow: hidden; }
    div[data-testid="stSidebarContent"] { background: #161b27; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# DATA LOADING & GENERATION
# ─────────────────────────────────────────────────────────────
CATEGORIES = ["Food", "Transport", "Rent", "Entertainment", "Shopping",
              "Health", "Education", "Utilities", "Travel", "Miscellaneous"]
INCOME_CATS = ["Salary", "Freelance", "Investment", "Part-time Job"]
PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Cash", "Net Banking"]

CAT_PARAMS = {
    "Food": (800, 300), "Transport": (500, 200), "Rent": (12000, 500),
    "Entertainment": (600, 250), "Shopping": (1500, 600), "Health": (400, 200),
    "Education": (2000, 800), "Utilities": (1200, 300), "Travel": (3000, 1500),
    "Miscellaneous": (300, 150)
}

@st.cache_data
def generate_synthetic_data(n_expense=300, seed=42):
    np.random.seed(seed)
    dates = pd.date_range("2024-01-01", "2024-12-31", periods=n_expense)
    dates = sorted(np.random.choice(dates, n_expense, replace=False))

    records = []
    for d in dates:
        cat = np.random.choice(CATEGORIES)
        mean, std = CAT_PARAMS[cat]
        amt = max(50, round(np.random.normal(mean, std), 2))
        records.append({
            "Date": pd.Timestamp(d), "Category": cat,
            "Description": f"{cat} expense",
            "Amount": amt, "Payment_Method": np.random.choice(PAYMENT_METHODS),
            "Type": "Expense"
        })

    for month in range(1, 13):
        for src, mean, std in [("Salary", 60000, 3000), ("Freelance", 12000, 4000)]:
            records.append({
                "Date": pd.Timestamp(f"2024-{month:02d}-{np.random.randint(1,5)}"),
                "Category": src, "Description": f"{src} credit",
                "Amount": max(5000, round(np.random.normal(mean, std), 2)),
                "Payment_Method": "Bank Transfer", "Type": "Income"
            })

    df = pd.DataFrame(records).sort_values("Date").reset_index(drop=True)
    df["Month"] = df["Date"].dt.month_name()
    df["Month_Num"] = df["Date"].dt.month
    df["Weekday"] = df["Date"].dt.day_name()
    df["Quarter"] = "Q" + df["Date"].dt.quarter.astype(str)
    df["Week"] = df["Date"].dt.isocalendar().week.astype(int)
    return df

def load_uploaded(file):
    df = pd.read_csv(file)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date", "Amount", "Category", "Type"])
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Category"] = df["Category"].str.strip().str.title()
    df["Type"] = df["Type"].str.strip().str.title()
    df["Month"] = df["Date"].dt.month_name()
    df["Month_Num"] = df["Date"].dt.month
    df["Weekday"] = df["Date"].dt.day_name()
    df["Quarter"] = "Q" + df["Date"].dt.quarter.astype(str)
    df["Week"] = df["Date"].dt.isocalendar().week.astype(int)
    if "Payment_Method" not in df.columns:
        df["Payment_Method"] = "Unknown"
    return df


# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/money.png", width=60)
    st.title("💰 Expense Tracker")
    st.markdown("---")

    # Data source
    data_source = st.radio("📂 Data Source", ["Use Synthetic Data", "Upload CSV"])

    if data_source == "Upload CSV":
        uploaded = st.file_uploader("Upload expenses.csv",
                                     type="csv",
                                     help="Columns: Date, Category, Description, Amount, Payment_Method, Type")
        df_raw = load_uploaded(uploaded) if uploaded else generate_synthetic_data()
        if not uploaded:
            st.info("No file uploaded — showing demo data.")
    else:
        n_records = st.slider("📊 Number of expense records", 100, 500, 300, 50)
        df_raw = generate_synthetic_data(n_expense=n_records)

    st.markdown("---")

    # Filters
    st.subheader("🔍 Filters")

    all_months = ["All"] + list(pd.date_range("2024-01-01","2024-12-31",freq="MS").strftime("%B"))
    month_sel = st.selectbox("📅 Month", all_months)

    type_sel = st.multiselect("💳 Transaction Type",
                               options=["Expense", "Income"],
                               default=["Expense", "Income"])

    expense_cats = [c for c in df_raw["Category"].unique() if c not in INCOME_CATS]
    cat_sel = st.multiselect("🏷️ Categories",
                              options=sorted(df_raw["Category"].unique()),
                              default=sorted(df_raw["Category"].unique()))

    payment_opts = sorted(df_raw["Payment_Method"].unique())
    pay_sel = st.multiselect("💰 Payment Method",
                              options=payment_opts,
                              default=payment_opts)

    st.markdown("---")

    # Budget alert
    st.subheader("🚨 Budget Alert")
    budget = st.number_input("Monthly Budget (₹)", min_value=1000, max_value=500000,
                              value=50000, step=1000)

    st.markdown("---")

    # Add manual expense
    st.subheader("➕ Add Expense")
    with st.expander("Log a new expense"):
        new_date = st.date_input("Date", value=date.today())
        new_cat = st.selectbox("Category", CATEGORIES)
        new_desc = st.text_input("Description", "")
        new_amt = st.number_input("Amount (₹)", min_value=1.0, value=100.0)
        new_pm = st.selectbox("Payment Method", PAYMENT_METHODS)
        new_type = st.selectbox("Type", ["Expense", "Income"])
        add_btn = st.button("✅ Add to Session")

    if "extra_rows" not in st.session_state:
        st.session_state.extra_rows = []

    if add_btn:
        st.session_state.extra_rows.append({
            "Date": pd.Timestamp(new_date),
            "Category": new_cat.title(),
            "Description": new_desc or f"{new_cat} entry",
            "Amount": new_amt,
            "Payment_Method": new_pm,
            "Type": new_type,
            "Month": pd.Timestamp(new_date).strftime("%B"),
            "Month_Num": pd.Timestamp(new_date).month,
            "Weekday": pd.Timestamp(new_date).day_name(),
            "Quarter": f"Q{pd.Timestamp(new_date).quarter}",
            "Week": int(pd.Timestamp(new_date).isocalendar().week),
        })
        st.success(f"Added ₹{new_amt:.0f} under {new_cat}!")


# ─────────────────────────────────────────────────────────────
# APPLY FILTERS
# ─────────────────────────────────────────────────────────────
if st.session_state.extra_rows:
    df_raw = pd.concat([df_raw, pd.DataFrame(st.session_state.extra_rows)], ignore_index=True)

df = df_raw.copy()
if month_sel != "All":
    df = df[df["Month"] == month_sel]
if type_sel:
    df = df[df["Type"].isin(type_sel)]
if cat_sel:
    df = df[df["Category"].isin(cat_sel)]
if pay_sel:
    df = df[df["Payment_Method"].isin(pay_sel)]


# ─────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────
st.title("💰 Expense Tracker Dashboard")
st.markdown(f"*Data-driven financial insights • {len(df):,} transactions shown*")

if df.empty:
    st.warning("⚠️ No data matches current filters. Please adjust sidebar filters.")
    st.stop()

# ─────────────────────────────────────────────────────────────
# KPI CARDS
# ─────────────────────────────────────────────────────────────
expenses_df = df[df["Type"] == "Expense"]
income_df   = df[df["Type"] == "Income"]

total_exp = expenses_df["Amount"].sum()
total_inc = income_df["Amount"].sum()
savings   = total_inc - total_exp
sav_rate  = (savings / total_inc * 100) if total_inc > 0 else 0

# Monthly avg expense for budget check
months_in_view = df["Month_Num"].nunique() or 1
monthly_avg_exp = total_exp / months_in_view
budget_status = "✅ Under Budget" if monthly_avg_exp <= budget else "🚨 Over Budget"

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""<div class="metric-card red">
    <h3>💸 Total Expenses</h3><h1>₹{total_exp:,.0f}</h1></div>""", unsafe_allow_html=True)
with c2:
    st.markdown(f"""<div class="metric-card green">
    <h3>💵 Total Income</h3><h1>₹{total_inc:,.0f}</h1></div>""", unsafe_allow_html=True)
with c3:
    color = "green" if savings >= 0 else "red"
    st.markdown(f"""<div class="metric-card {color}">
    <h3>🏦 Net Savings</h3><h1>₹{savings:,.0f}</h1></div>""", unsafe_allow_html=True)
with c4:
    color = "blue" if monthly_avg_exp <= budget else "orange"
    st.markdown(f"""<div class="metric-card {color}">
    <h3>📊 Budget Status</h3><h1>{budget_status}</h1></div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# ROW 1: CATEGORY BAR + PIE
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">📊 Spending Breakdown</div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 2])

with col1:
    cat_sum = expenses_df.groupby("Category")["Amount"].sum().sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(8, 4), facecolor="#0e1117")
    ax.set_facecolor("#1e2130")
    bars = ax.barh(cat_sum.index, cat_sum.values,
                   color=sns.color_palette("Set2", len(cat_sum)))
    ax.set_title("Total Expense by Category", color="white", fontsize=13, fontweight="bold")
    ax.tick_params(colors="white")
    ax.spines["bottom"].set_color("#444")
    ax.spines["left"].set_color("#444")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for bar, val in zip(bars, cat_sum.values):
        ax.text(val + 200, bar.get_y() + bar.get_height()/2,
                f"₹{val:,.0f}", va="center", color="white", fontsize=8)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    if not cat_sum.empty:
        fig, ax = plt.subplots(figsize=(5, 5), facecolor="#0e1117")
        ax.set_facecolor("#0e1117")
        colors = sns.color_palette("Set2", len(cat_sum))
        wedges, texts, autotexts = ax.pie(
            cat_sum.values, labels=cat_sum.index,
            autopct="%1.1f%%", startangle=140, colors=colors,
            textprops={"color": "white", "fontsize": 8}
        )
        for at in autotexts:
            at.set_color("white")
            at.set_fontsize(7)
        ax.set_title("Expense Distribution", color="white", fontsize=13, fontweight="bold")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()


# ─────────────────────────────────────────────────────────────
# ROW 2: MONTHLY TREND
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">📈 Monthly Trend Analysis</div>', unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    monthly_exp = df_raw[df_raw["Type"]=="Expense"].groupby("Month_Num")["Amount"].sum()
    monthly_inc = df_raw[df_raw["Type"]=="Income"].groupby("Month_Num")["Amount"].sum()
    months_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

    fig, ax = plt.subplots(figsize=(10, 4), facecolor="#0e1117")
    ax.set_facecolor("#1e2130")
    ax.plot(monthly_exp.index, monthly_exp.values, marker="o",
            color="#e74c3c", label="Expense", linewidth=2.5)
    ax.fill_between(monthly_exp.index, monthly_exp.values, alpha=0.15, color="#e74c3c")
    ax.plot(monthly_inc.index, monthly_inc.values, marker="o",
            color="#2ecc71", label="Income", linewidth=2.5)
    ax.fill_between(monthly_inc.index, monthly_inc.values, alpha=0.15, color="#2ecc71")
    ax.axhline(budget, color="#f39c12", linestyle="--", linewidth=1.5, label=f"Budget ₹{budget:,}")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(months_labels, color="white", fontsize=9)
    ax.tick_params(colors="white")
    ax.set_title("Monthly Income vs Expense vs Budget", color="white", fontsize=13, fontweight="bold")
    ax.legend(facecolor="#1e2130", labelcolor="white")
    for spine in ax.spines.values():
        spine.set_color("#444")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    st.markdown("**📋 Monthly Summary**")
    monthly_table = pd.DataFrame({
        "Expense": monthly_exp,
        "Income": monthly_inc,
        "Savings": monthly_inc.fillna(0) - monthly_exp.fillna(0)
    }).fillna(0)
    monthly_table.index = [months_labels[i-1] for i in monthly_table.index]
    monthly_table = monthly_table.map(lambda x: f"₹{x:,.0f}")
    st.dataframe(monthly_table, use_container_width=True, height=380)


# ─────────────────────────────────────────────────────────────
# ROW 3: WEEKDAY + PAYMENT METHOD
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">🗓️ Behavioral Patterns</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    wd = expenses_df["Weekday"].value_counts().reindex(order, fill_value=0)
    fig, ax = plt.subplots(figsize=(7, 3.5), facecolor="#0e1117")
    ax.set_facecolor("#1e2130")
    colors = sns.color_palette("coolwarm", 7)
    ax.bar(wd.index, wd.values, color=colors)
    ax.set_title("Expense Transactions by Weekday", color="white", fontsize=12, fontweight="bold")
    ax.tick_params(colors="white")
    plt.xticks(rotation=25, ha="right")
    for spine in ax.spines.values():
        spine.set_color("#444")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    pm = expenses_df["Payment_Method"].value_counts()
    fig, ax = plt.subplots(figsize=(7, 3.5), facecolor="#0e1117")
    ax.set_facecolor("#1e2130")
    sns.barplot(x=pm.values, y=pm.index, ax=ax,
                palette=sns.color_palette("muted", len(pm)), orient="h")
    ax.set_title("Expense by Payment Method", color="white", fontsize=12, fontweight="bold")
    ax.tick_params(colors="white")
    for spine in ax.spines.values():
        spine.set_color("#444")
    for bar, val in zip(ax.patches, pm.values):
        ax.text(val + 1, bar.get_y() + bar.get_height()/2,
                str(val), va="center", color="white", fontsize=9)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()


# ─────────────────────────────────────────────────────────────
# ROW 4: QUARTERLY + TOP SPENDING DAYS
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">📆 Quarterly & Daily Analysis</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    q_data = expenses_df.groupby("Quarter")["Amount"].sum()
    fig, ax = plt.subplots(figsize=(6, 3.5), facecolor="#0e1117")
    ax.set_facecolor("#1e2130")
    bars = ax.bar(q_data.index, q_data.values,
                  color=["#3498db","#2ecc71","#e74c3c","#f39c12"])
    for bar, val in zip(bars, q_data.values):
        ax.text(bar.get_x() + bar.get_width()/2, val + 500,
                f"₹{val/1000:.0f}K", ha="center", color="white", fontsize=9)
    ax.set_title("Quarterly Expense Breakdown", color="white", fontsize=12, fontweight="bold")
    ax.tick_params(colors="white")
    for spine in ax.spines.values():
        spine.set_color("#444")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    # Top 10 highest single expenses
    top_exp = expenses_df.nlargest(10, "Amount")[["Date","Category","Description","Amount","Payment_Method"]]
    top_exp["Date"] = top_exp["Date"].dt.strftime("%d %b %Y")
    top_exp["Amount"] = top_exp["Amount"].apply(lambda x: f"₹{x:,.0f}")
    st.markdown("**🔝 Top 10 Highest Expenses**")
    st.dataframe(top_exp.reset_index(drop=True), use_container_width=True, height=260)


# ─────────────────────────────────────────────────────────────
# ROW 5: SAVINGS RATE GAUGE + CATEGORY HEATMAP
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">💡 Advanced Insights</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 2])

with col1:
    # Savings rate gauge (simple matplotlib)
    fig, ax = plt.subplots(figsize=(4.5, 4), facecolor="#0e1117", subplot_kw=dict(polar=False))
    ax.set_facecolor("#0e1117")
    ax.axis("off")
    rate = max(-100, min(100, sav_rate))
    color = "#2ecc71" if rate >= 20 else "#f39c12" if rate >= 0 else "#e74c3c"
    ax.text(0.5, 0.55, f"{rate:.1f}%", ha="center", va="center",
            fontsize=42, color=color, fontweight="bold", transform=ax.transAxes)
    ax.text(0.5, 0.3, "Savings Rate", ha="center", va="center",
            fontsize=14, color="white", transform=ax.transAxes)
    status = "Excellent 🌟" if rate >= 30 else "Good 👍" if rate >= 20 else "Fair ⚠️" if rate >= 0 else "Deficit 🚨"
    ax.text(0.5, 0.18, status, ha="center", va="center",
            fontsize=12, color=color, transform=ax.transAxes)
    ax.set_title("Financial Health", color="white", fontsize=13, fontweight="bold", pad=10)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    # Category × Month heatmap
    pivot = expenses_df.pivot_table(values="Amount", index="Category",
                                     columns="Month_Num", aggfunc="sum", fill_value=0)
    pivot.columns = [["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][c-1]
                     for c in pivot.columns]
    if not pivot.empty:
        fig, ax = plt.subplots(figsize=(10, 4), facecolor="#0e1117")
        ax.set_facecolor("#1e2130")
        sns.heatmap(pivot, ax=ax, cmap="YlOrRd", fmt=".0f",
                    annot=True, linewidths=0.5, linecolor="#1e2130",
                    cbar_kws={"label": "Amount (₹)"})
        ax.set_title("Category × Month Spending Heatmap", color="white",
                     fontsize=12, fontweight="bold")
        ax.tick_params(colors="white")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()


# ─────────────────────────────────────────────────────────────
# INSIGHTS BOX
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">🧠 Auto-Generated Insights</div>', unsafe_allow_html=True)

insights = []
if not expenses_df.empty:
    top_cat = expenses_df.groupby("Category")["Amount"].sum().idxmax()
    top_cat_amt = expenses_df.groupby("Category")["Amount"].sum().max()
    insights.append(f"🔴 <b>Highest spend category:</b> {top_cat} — ₹{top_cat_amt:,.0f} total spent.")

    if monthly_avg_exp > budget:
        over = monthly_avg_exp - budget
        insights.append(f"🚨 <b>Budget Alert:</b> Average monthly expense ₹{monthly_avg_exp:,.0f} exceeds your ₹{budget:,} budget by ₹{over:,.0f}.")
    else:
        under = budget - monthly_avg_exp
        insights.append(f"✅ <b>Budget On Track:</b> You're ₹{under:,.0f} under your monthly budget on average.")

    if sav_rate > 0:
        insights.append(f"💰 <b>Savings Rate:</b> {sav_rate:.1f}% — {'Great discipline!' if sav_rate >= 20 else 'Try to save at least 20%.'}")
    else:
        insights.append(f"🚨 <b>Spending Deficit:</b> Expenses exceed income by ₹{abs(savings):,.0f}. Review your spending urgently.")

    top_pm = expenses_df["Payment_Method"].value_counts().idxmax()
    insights.append(f"💳 <b>Preferred Payment:</b> {top_pm} is your most used payment method.")

    top_weekday = expenses_df["Weekday"].value_counts().idxmax()
    insights.append(f"📅 <b>Peak Spending Day:</b> {top_weekday}s see the most transactions.")

for ins in insights:
    st.markdown(f'<div class="insight-box">{ins}</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# RAW DATA TABLE + DOWNLOAD
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">📋 Transaction Data</div>', unsafe_allow_html=True)

show_raw = st.checkbox("📂 Show Transaction Table", value=False)
if show_raw:
    display_df = df[["Date","Category","Description","Amount","Payment_Method","Type","Month","Weekday"]].copy()
    display_df["Date"] = display_df["Date"].dt.strftime("%d %b %Y")
    display_df["Amount"] = display_df["Amount"].apply(lambda x: f"₹{x:,.2f}")
    st.dataframe(display_df, use_container_width=True, height=350)

# Download button
csv_buffer = io.BytesIO()
df.to_csv(csv_buffer, index=False)
csv_buffer.seek(0)
st.download_button(
    label="⬇️ Download Filtered Data as CSV",
    data=csv_buffer,
    file_name=f"expense_data_{datetime.today().strftime('%Y%m%d')}.csv",
    mime="text/csv"
)


# ─────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style='text-align:center; color:#666; font-size:13px;'>
    💰 Expense Tracker App • Built with Python & Streamlit • Data Science Portfolio Project<br>
    <i>Categories: Food | Transport | Rent | Entertainment | Shopping | Health | Education | Utilities | Travel</i>
</div>
""", unsafe_allow_html=True)
