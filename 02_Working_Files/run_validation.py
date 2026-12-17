
import pandas as pd

# Common cleaning function for validation tests
def clean_records(data):
    data = data.drop_duplicates().copy()
    data["category"] = data["category"].astype("string").str.strip().str.title()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")

    invalid = data["date"].isna() | data["unit_price"].isna()

    quarantine = data[invalid].copy()
    clean = data[~invalid].copy()

    clean["sales_amount"] = 0.0
    valid_sales = clean["returned"] == 0
    clean.loc[valid_sales, "sales_amount"] = (
        clean.loc[valid_sales, "quantity"]
        * clean.loc[valid_sales, "unit_price"]
    )

    return clean, quarantine


tests = []

# TEST 01: Normal input
normal_data = pd.DataFrame([{
    "order_id": "SYN-001",
    "date": "2026-01-10",
    "region": "North",
    "category": " office ",
    "quantity": 2,
    "unit_price": 100.0,
    "unit_cost": 70.0,
    "returned": 0
}])

clean, quarantine = clean_records(normal_data)
passed = len(clean) == 1 and len(quarantine) == 0 and clean.iloc[0]["sales_amount"] == 200

tests.append({
    "test_id": "TEST-01",
    "test_case": "Normal synthetic input",
    "expected": "1 accepted row, 0 quarantined rows, sales amount 200",
    "observed": f"{len(clean)} accepted, {len(quarantine)} quarantined, sales amount {clean.iloc[0]['sales_amount']}",
    "pass_fail": "PASS" if passed else "FAIL",
    "evidence": "Synthetic normal input test"
})

# TEST 02: Missing input file
try:
    pd.read_csv("02_Working_Files/file_that_does_not_exist.csv")
    observed = "No error raised"
    passed = False
except FileNotFoundError:
    observed = "FileNotFoundError handled successfully"
    passed = True

tests.append({
    "test_id": "TEST-02",
    "test_case": "Missing input file",
    "expected": "Missing file should raise FileNotFoundError",
    "observed": observed,
    "pass_fail": "PASS" if passed else "FAIL",
    "evidence": "Missing file simulation"
})

# TEST 03: Constraint violation
bad_data = pd.DataFrame([
    {
        "order_id": "SYN-002",
        "date": "invalid-date",
        "region": "East",
        "category": "Office",
        "quantity": 2,
        "unit_price": 100.0,
        "unit_cost": 70.0,
        "returned": 0
    },
    {
        "order_id": "SYN-003",
        "date": "2026-01-10",
        "region": "West",
        "category": "Electronics",
        "quantity": 1,
        "unit_price": None,
        "unit_cost": 50.0,
        "returned": 0
    }
])

clean, quarantine = clean_records(bad_data)
passed = len(clean) == 0 and len(quarantine) == 2

tests.append({
    "test_id": "TEST-03",
    "test_case": "Invalid date and missing price",
    "expected": "0 accepted rows, 2 quarantined rows",
    "observed": f"{len(clean)} accepted, {len(quarantine)} quarantined",
    "pass_fail": "PASS" if passed else "FAIL",
    "evidence": "Synthetic constraint violation test"
})

# Save validation results
result = pd.DataFrame(tests)
result.to_csv("03_Output_Files/validation_results.csv", index=False)

print(result.to_string(index=False))
print("\nValidation results saved successfully!")
