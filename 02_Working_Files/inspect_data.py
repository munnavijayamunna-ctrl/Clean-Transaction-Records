
import pandas as pd

# Read original CSV
df = pd.read_csv("01_Input_Files/retail-sales-raw.csv")

# Display exact duplicate records
print("\nEXACT DUPLICATE RECORDS:")
print(
    df[df.duplicated(keep=False)]
    .sort_values("order_id")
    .head(10)
)

# Display duplicate order ID records
print("\nDUPLICATE ORDER ID RECORDS:")
print(
    df[df["order_id"].duplicated(keep=False)]
    .sort_values("order_id")
    .head(10)
)
