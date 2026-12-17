# Clean Transaction Records

## 1. Project Overview
The purpose of this project is to clean retail transaction records and improve data quality.

## 2. Input Files
The main input dataset is `retail-sales-raw.csv`.

Other supporting files:
- `task-brief.pdf`
- `learning-guide.pdf`
- `submission-checklist.pdf`
- `data-dictionary.xlsx`
- `validation-template.csv`

The original input files are stored in `01_Input_Files`.

## 3. Tools Used
- Python 3.14.3
- Pandas 3.1.2
- Openpyxl 3.1.5
- Visual Studio Code

## 4. Data Cleaning Process
1. Loaded and inspected the original transaction dataset.
2. Identified missing values, invalid dates, and exact duplicate records.
3. Removed exact duplicate rows while keeping the first occurrence.
4. Trimmed spaces and standardized category names.
5. Converted dates into a consistent date format.
6. Moved records with invalid dates or missing unit prices into quarantine.
7. Calculated sales amount using quantity multiplied by unit price for valid, non-returned transactions.
8. Saved the cleaned and quarantined records separately.

## 5. Data Cleaning Results

| Description | Records |
|---|---:|
| Original records | 525 |
| Exact duplicate rows removed | 25 |
| Records after duplicate removal | 500 |
| Quarantined records | 17 |
| Accepted clean records | 483 |

Reconciliation: 483 accepted + 17 quarantined = 500 records after duplicate removal.

## 6. Validation Results
Three scenario-based validation tests were completed.

- TEST-01: Normal synthetic input — PASS.
- TEST-02: Missing input file — PASS.
- TEST-03: Invalid date and missing price — PASS.

The validation tests used synthetic examples and did not modify the original dataset.

## 7. Quality Checks
The cleaned dataset was checked for:
- Missing values
- Exact duplicate rows
- Invalid dates
- Missing unit prices

All these checks returned zero issues in the cleaned dataset.

## 8. Assumptions
- Only exact duplicate rows were removed.
- The first occurrence of an exact duplicate was retained.
- Category labels were trimmed and standardized.
- Records with invalid dates or missing unit prices were quarantined.
- Returned transactions were assigned a sales amount of 0.
- Missing values were not filled with estimated values.

## 9. Output Files
The output files are stored in `03_Output_Files`.

- `cleaned_transactions.csv` — cleaned transaction records.
- `quarantined_records.csv` — records excluded from the clean dataset.
- `quality_log.csv` — data quality issues and actions taken.
- `validation_results.csv` — scenario-based validation test results.
- `README.md` — project documentation.

## 10. Limitations
- The project uses a fictional retail transaction dataset.
- No missing values were estimated or imputed.
- Scenario-based validation tests use synthetic sample records.
- No external database validation was performed.
