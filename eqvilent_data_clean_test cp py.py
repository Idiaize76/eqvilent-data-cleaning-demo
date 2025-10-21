import pandas as pd
import numpy as np

# --- STEP 1: Create sample trading data ---
data = {
    "Stock": ["AAPL", "AAPL", "MSFT", "MSFT", "GOOG", "GOOG"],
    "Date": pd.date_range("2024-01-01", periods=6, freq="D"),
    "Price": [187.5, 188.9, 412.0, 415.5, np.nan, 135.3],
    "Volume": [5000, 6200, np.nan, 7100, 4500, 4700],
}

df = pd.DataFrame(data)

# --- STEP 2: Inspect the data ---
print("Raw data:\n", df, "\n")

# --- STEP 3: Handle missing values (future-proof syntax) ---
df["Price"] = df["Price"].fillna(df["Price"].mean())
df["Volume"] = df["Volume"].fillna(df["Volume"].median())

# --- STEP 4: Calculate daily value traded ---
df["Value_Traded"] = df["Price"] * df["Volume"]

# --- STEP 5: Basic summary stats ---
summary = df.groupby("Stock")[["Price", "Volume", "Value_Traded"]].mean().round(2)
print("Cleaned summary:\n", summary)
# --- STEP 6: Export results to files ---
import os
from datetime import datetime
out_dir = r"C:\Users\Admin\Desktop"
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
csv_path  = os.path.join(out_dir, f"cleaned_summary_{stamp}.csv")
xlsx_path = os.path.join(out_dir, f"cleaned_summary_{stamp}.xlsx")
summary.to_csv(csv_path, index=True)
summary.to_excel(xlsx_path, index=True)
print("\nFiles saved successfully:")
print(csv_path)
print(xlsx_path)
