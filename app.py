import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt

# --- File to store expense data ---
DATA_FILE = "expenses.csv"

# --- Load or initialize data ---
if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(columns=["Date", "Category", "Description", "Amount"])
    df.to_csv(DATA_FILE, index=False)

# --- Streamlit Page Config ---
st.set_page_config(page_title="💸 Expense Tracker", layout="centered")
st.title("💸 Personal Expense Tracker")
st.markdown("Track and visualize your daily expenses with ease.")

# --- Expense Entry Form ---
with st.form("expense_form"):
    col1, col2 = st.columns(2)

    with col1:
        date = st.date_input("Date")
        category = st.selectbox("Category", ["Food", "Transport", "Utilities", "Shopping", "Health", "Other"])
    with col2:
        description = st.text_input("Description")
        amount = st.number_input("Amount", min_value=0.0, format="%.2f")

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        new_entry = pd.DataFrame([[date, category, description, amount]],
                                 columns=["Date", "Category", "Description", "Amount"])
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_csv(DATA_FILE, index=False)
        st.success("✅ Expense added!")

# --- Display Table ---
st.subheader("📊 Expense History")

if df.empty:
    st.info("No expenses recorded yet.")
else:
    st.dataframe(df.sort_values(by="Date", ascending=False), use_container_width=True)

    # --- Summary Metrics ---
    st.subheader("📈 Summary")
    total = df["Amount"].sum()
    st.metric("Total Expenses", f"${total:,.2f}")

    # --- Category Bar Chart ---
    st.subheader("📊 Expenses by Category")
    category_summary = df.groupby("Category")["Amount"].sum().sort_values(ascending=True)

    fig, ax = plt.subplots()
    category_summary.plot(kind="barh", color="skyblue", ax=ax)
    ax.set_xlabel("Total Amount ($)")
    ax.set_ylabel("Category")
    ax.set_title("Expenses by Category")
    st.pyplot(fig)
with open(DATA_FILE, "rb") as file:
    st.download_button("📥 Download CSV", file, file_name="expenses.csv")
