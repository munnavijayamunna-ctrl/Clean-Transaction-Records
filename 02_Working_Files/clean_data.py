
import pandas as pd
from pathlib import Path

# Read original data
df = pd.read_csv("01_Input_Files/retail-sales-raw.csv")

original_count = len(df)

# Remove exact duplicate rows, keeping first copy
df = df.drop_duplicates().copy()

# Clean category labels
df["category"] = df["category"].astype("string").str.strip().str.title()

# Validate dates
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Identify rows that cannot be accepted
invalid_date = df["date"].isna()
missing_price = df["unit_price"].isna()

# Quarantine invalid records
quarantine = df[invalid_date | missing_price].copy()

# Keep only valid records
clean = df[~(invalid_date | missing_price)].copy()

# Calculate sales amount only for non-returned records
clean["sales_amount"] = 0.0
clean.loc[clean["returned"] == 0, "sales_amount"] = (
    clean.loc[clean["returned"] == 0, "quantity"]
    * clean.loc[clean["returned"] == 0, "unit_price"]
)

# Save outputs
Path("03_Output_Files").mkdir(exist_ok=True)

clean.to_csv("03_Output_Files/cleaned_transactions.csv", index=False)
quarantine.to_csv("03_Output_Files/quarantined_records.csv", index=False)

# Print reconciliation
print("Original rows:", original_count)
print("After duplicate removal:", len(df))
print("Exact duplicates removed:", original_count - len(df))
print("Quarantined rows:", len(quarantine))
print("Accepted clean rows:", len(clean))
print("Reconciliation:", len(clean) + len(quarantine), "=", len(df))
print("Cleaning completed successfully!")
