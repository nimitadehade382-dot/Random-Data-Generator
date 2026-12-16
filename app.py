import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="4 Random Data Generator", layout="wide")
st.title("🎲 4 Random Data Generator")
st.markdown("Generate 4 types of random datasets or a multi-column random dataset, preview, and download as CSV.")

st.sidebar.header("⚙️ Settings")
n_rows = st.sidebar.slider("Number of rows", 10, 5000, 100, step=10)
seed = st.sidebar.number_input("Random seed (0 = random)", min_value=0, max_value=99999, value=42)
use_seed = seed if seed != 0 else None

st.divider()

tab1, tab2, tab3, tab4, tab_all = st.tabs(
    ["1️⃣ Random Numbers", "2️⃣ Random Categories", "3️⃣ Random Dates", "4️⃣ Random Mixed", "📦 Combined (4 cols)"]
)

# -----------------------------
# Tab 1: Random Numbers
# -----------------------------
with tab1:
    st.subheader("Random Numbers Dataset")
    rng = np.random.default_rng(use_seed)
    df_num = pd.DataFrame({
        "id": range(1, n_rows + 1),
        "random_int": rng.integers(1, 1000, n_rows),
        "random_float": np.round(rng.uniform(0, 100, n_rows), 2),
        "random_normal": np.round(rng.normal(50, 10, n_rows), 2),
    })
    st.dataframe(df_num, use_container_width=True)
    st.download_button("⬇️ Download CSV", df_num.to_csv(index=False).encode(), "random_numbers.csv", "text/csv")

# -----------------------------
# Tab 2: Random Categories
# -----------------------------
with tab2:
    st.subheader("Random Categories Dataset")
    rng = np.random.default_rng(use_seed)
    names = ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fatima", "George", "Hina"]
    cities = ["Mumbai", "Delhi", "Pune", "Bangalore", "Chennai", "Kolkata"]
    products = ["Laptop", "Phone", "Tablet", "Headphones", "Camera"]

    df_cat = pd.DataFrame({
        "id": range(1, n_rows + 1),
        "name": rng.choice(names, n_rows),
        "city": rng.choice(cities, n_rows),
        "product": rng.choice(products, n_rows),
        "status": rng.choice(["Active", "Inactive", "Pending"], n_rows),
    })
    st.dataframe(df_cat, use_container_width=True)
    st.download_button("⬇️ Download CSV", df_cat.to_csv(index=False).encode(), "random_categories.csv", "text/csv")

# -----------------------------
# Tab 3: Random Dates
# -----------------------------
with tab3:
    st.subheader("Random Dates Dataset")
    rng = np.random.default_rng(use_seed)
    start = pd.Timestamp("2023-01-01")
    random_days = rng.integers(0, 730, n_rows)  # 2 years range
    dates = start + pd.to_timedelta(random_days, unit="D")

    df_dates = pd.DataFrame({
        "id": range(1, n_rows + 1),
        "date": dates,
        "year": dates.year,
        "month": dates.month,
        "day_of_week": dates.day_name(),
    })
    st.dataframe(df_dates, use_container_width=True)
    st.download_button("⬇️ Download CSV", df_dates.to_csv(index=False).encode(), "random_dates.csv", "text/csv")

# -----------------------------
# Tab 4: Random Mixed (with some missing values)
# -----------------------------
with tab4:
    st.subheader("Random Mixed Dataset (with optional missing values)")
    rng = np.random.default_rng(use_seed)
    df_mixed = pd.DataFrame({
        "id": range(1, n_rows + 1),
        "category": rng.choice(["A", "B", "C", "D"], n_rows),
        "value": np.round(rng.uniform(10, 500, n_rows), 2),
        "quantity": rng.integers(1, 50, n_rows),
        "flag": rng.choice([True, False], n_rows),
        "note": rng.choice(["ok", "check", "urgent", "verified"], n_rows),
    })

    add_missing = st.checkbox("Inject random missing values (10%)", value=True)
    if add_missing:
        mask = rng.random(df_mixed.shape) < 0.10
        df_mixed = df_mixed.mask(mask)

    st.dataframe(df_mixed, use_container_width=True)
    st.download_button("⬇️ Download CSV", df_mixed.to_csv(index=False).encode(), "random_mixed.csv", "text/csv")

# -----------------------------
# Tab 5: Combined 4 Random Columns
# -----------------------------
with tab_all:
    st.subheader("Combined Dataset — 4 Random Columns")
    rng = np.random.default_rng(use_seed)
    df_all = pd.DataFrame({
        "id": range(1, n_rows + 1),
        "random_int": rng.integers(1, 1000, n_rows),
        "random_float": np.round(rng.uniform(0, 100, n_rows), 2),
        "random_category": rng.choice(["Alpha", "Beta", "Gamma", "Delta"], n_rows),
        "random_date": pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.integers(0, 365, n_rows), unit="D"),
    })
    st.dataframe(df_all, use_container_width=True)
    st.download_button("⬇️ Download CSV", df_all.to_csv(index=False).encode(), "combined_random_4cols.csv", "text/csv")
