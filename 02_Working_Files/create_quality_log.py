
import pandas as pd

log = [
    ["Exact duplicate rows", 25, "Removed duplicate copies; kept first copy"],
    ["Invalid dates", 12, "Moved affected records to quarantine"],
    ["Missing unit prices", 10, "Moved affected records to quarantine"],
    ["Category labels", "Checked", "Trimmed spaces and standardized capitalization"]
]

df = pd.DataFrame(
    log,
    columns=["Issue", "Count_or_Status", "Action_Taken"]
)

df.to_csv("03_Output_Files/quality_log.csv", index=False)

print("Quality log created successfully!")
print(df)
