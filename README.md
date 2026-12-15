# Customer Data Cleaner

A simple Python script that reads customer data from a CSV file, removes the invalid rows, and saves the clean data as a JSON file.

## Project Structure

```
Level-1/
├── data/
│   └── customers.csv          # input file (raw customer data)
├── output/
│   └── clean_customers.json   # output file (created by the script)
├── clean_customers.py         # main script
└── README.md
```

## Requirements

- Python 3.x
- No extra libraries needed (uses only `csv`, `json` and `os`)

## How to Run

Open a terminal in the project folder and run:

```
python clean_customers.py
```

## Validation Rules

A row is skipped if any of these are true:

| Rule | Example of invalid value |
|------|--------------------------|
| Any field is empty | `name` is blank |
| `id` is not a number | `abc` |
| `age` is not a number | `abc` |
| `age` is outside 1–119 | `150`, `-4` |
| `email` is not valid | `karthik.iyer.gmail.com` |

Extra spaces around values are removed, and emails are saved in lowercase.

## Sample Output

Terminal:

```
=============================================
        CUSTOMER DATA CLEANING REPORT
=============================================
Total rows read    : 18
Valid rows saved   : 8
Invalid rows found : 10
---------------------------------------------
Skipped rows:
  Line 4   -> missing email
  ...
```

`output/clean_customers.json`:

```json
[
    {
        "id": 101,
        "name": "Aarav Sharma",
        "email": "aarav.sharma@gmail.com",
        "age": 29,
        "city": "Mumbai"
    }
]
```

## What I Learned

- Reading CSV files with `csv.DictReader`
- Validating data and handling bad values with `try/except`
- Writing valid JSON with `json.dump`
