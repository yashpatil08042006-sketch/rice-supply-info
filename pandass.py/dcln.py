import pandas as pd

# ── 1. LOAD ──────────────────────────────────────────────────────────────────
df = pd.read_csv(
    "tradeindia_rice_sellers45.csv",
    na_values=["NA", "missing", "-", "", "N/A", "n/a", "null", "NULL"]
)

print("Shape:", df.shape)
print("\nColumn names:", df.columns.tolist())
print("\nFirst look:\n", df.head())

# ── 2. INSPECT MISSING VALUES ────────────────────────────────────────────────
print("\nMissing per column:\n", df.isna().sum())
print("\nMissing % :\n", (df.isna().sum() / len(df) * 100).round(2))

# ── 3. DROP DUPLICATES ───────────────────────────────────────────────────────
before = len(df)
df = df.drop_duplicates()
print(f"\nRemoved {before - len(df)} duplicate rows")

# ── 4. HANDLE MISSING VALUES ─────────────────────────────────────────────────
# Drop rows where ALL values are missing
df = df.dropna(how="all")

# For numeric columns → fill with median
num_cols = df.select_dtypes(include="number").columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# For text columns → fill with "Unknown"
str_cols = df.select_dtypes(include="object").columns
df[str_cols] = df[str_cols].fillna("Unknown")

# ── 5. STRING CLEANING ───────────────────────────────────────────────────────
for col in str_cols:
    df[col] = (
        df[col]
        .str.strip()          # remove leading/trailing spaces
        .str.lower()          # lowercase everything
        .str.replace(r"\s+", " ", regex=True)   # collapse extra spaces
        .str.replace(r"[^\w\s,.-]", "", regex=True)  # remove odd symbols
    )

# ── 6. FIX DATA TYPES ────────────────────────────────────────────────────────
# Example: if there's a price column stored as string like "₹120"
# df["price"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)

# Example: parse a date column
# df["date"] = pd.to_datetime(df["date"], errors="coerce")

# ── 7. RENAME COLUMNS (optional but good practice) ───────────────────────────
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# ── 8. RESET INDEX ───────────────────────────────────────────────────────────
df = df.reset_index(drop=True)

# ── 9. FINAL SUMMARY ─────────────────────────────────────────────────────────
print("\nCleaned shape:", df.shape)
print("\nData types:\n", df.dtypes)
print("\nRemaining nulls:\n", df.isna().sum())
print("\nSample:\n", df.head())

import pandas as pd
import os
from datetime import datetime



# ── 1. BASIC SAVE ─────────────────────────────────────────────────────────────
df.to_csv("rice_cleaned_final.csv", index=False)
print("✅ Saved: rice_cleaned_final.csv")

# ── 2. SAVE WITH OPTIONS (recommended) ───────────────────────────────────────
df.to_csv(
    "tradeindia_rice_sellers_cleaned.csv",
    index=False,           # don't write row numbers as a column
    encoding="utf-8-sig",  # utf-8-sig handles special chars (₹ etc.) in Excel
    na_rep="",             # how to represent NaN in the file
    float_format="%.2f"    # round floats to 2 decimal places
)

# ── 3. SAVE WITH TIMESTAMP (avoid overwriting old files) ─────────────────────
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"rice_sellers_cleaned_{timestamp}.csv"
df.to_csv(filename, index=False, encoding="utf-8-sig")
print(f"✅ Saved with timestamp: {filename}")

# ── 4. VERIFY THE SAVED FILE ─────────────────────────────────────────────────
verify = pd.read_csv("tradeindia_rice_sellers_cleaned.csv")
print("\nVerification:")
print("  Rows   :", len(verify))
print("  Columns:", verify.columns.tolist())
print("  Nulls  :\n", verify.isna().sum())
print("\nPreview:\n", verify.head())