
import pandas as pd

df = pd.read_csv("01_Input_Files/retail-sales-raw.csv")

dates = pd.to_datetime(df["date"], errors="coerce")

results = {
    "Check": [
        "Total Records",
        "Exact Duplicate Rows",
        "Duplicate Order IDs",
        "Invalid Dates",
        "Missing Unit Prices"
    ],
    "Count": [
        len(df),
        df.duplicated().sum(),
        df["order_id"].duplicated().sum(),
        dates.isnull().sum(),
        df["unit_price"].isnull().sum()
    ]
}

report = pd.DataFrame(results)

report.to_csv("02_Working_Files/quality_check_results.csv", index=False)

print("Quality check results saved successfully!")
print(report)
