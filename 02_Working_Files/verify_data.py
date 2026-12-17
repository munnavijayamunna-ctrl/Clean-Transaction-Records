
import pandas as pd

clean = pd.read_csv("03_Output_Files/cleaned_transactions.csv")
quarantine = pd.read_csv("03_Output_Files/quarantined_records.csv")

print("CLEANED DATA VERIFICATION")
print("-------------------------")

print("Cleaned Rows:", len(clean))
print("Quarantined Rows:", len(quarantine))

print("\nMissing Values in Cleaned Data:")
print(clean.isnull().sum())

print("\nDuplicate Rows in Cleaned Data:")
print(clean.duplicated().sum())

print("\nInvalid Dates in Cleaned Data:")
print(pd.to_datetime(clean["date"], errors="coerce").isnull().sum())

print("\nMissing Unit Prices in Cleaned Data:")
print(clean["unit_price"].isnull().sum())

print("\nSales Amount Column:")
print(clean[["quantity", "unit_price", "returned", "sales_amount"]].head())
