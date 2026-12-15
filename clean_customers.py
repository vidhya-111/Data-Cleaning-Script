# Customer Data Cleaner
# Reads customer data from a CSV file, removes invalid rows,
# and saves the clean records as a JSON file.

import csv
import json
import os

# File locations (relative to this script, so it works from any folder)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE_DIR, "data", "customers.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "output", "clean_customers.json")

REQUIRED_FIELDS = ["id", "name", "email", "age", "city"]


def read_csv(file_path):
    """Read the CSV file and return a list of rows (as dictionaries)."""
    with open(file_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def is_valid_email(email):
    """Basic email check: needs an @ and a dot in the domain part."""
    if email.count("@") != 1:
        return False
    username, domain = email.split("@")
    return username != "" and "." in domain


def check_row(row):
    """
    Check a single row.
    Returns (cleaned_row, None) if valid, or (None, reason) if invalid.
    """
    # Remove extra spaces around every value
    # (missing values in short rows come through as None)
    data = {}
    for field in REQUIRED_FIELDS:
        value = row.get(field)
        data[field] = value.strip() if value else ""

    # All fields must be filled in
    for field in REQUIRED_FIELDS:
        if data[field] == "":
            return None, f"missing {field}"

    # id must be a number
    if not data["id"].isdigit():
        return None, "id is not a number"

    # age must be a number in a realistic range
    try:
        age = int(data["age"])
    except ValueError:
        return None, "age is not a number"

    if age < 1 or age > 119:
        return None, "age out of range"

    if not is_valid_email(data["email"]):
        return None, "invalid email"

    cleaned_row = {
        "id": int(data["id"]),
        "name": data["name"],
        "email": data["email"].lower(),
        "age": age,
        "city": data["city"],
    }
    return cleaned_row, None


def save_json(records, file_path):
    """Save the list of records to a JSON file."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def print_summary(total, valid_rows, skipped_rows):
    """Print a short report of what happened."""
    print("=" * 45)
    print("        CUSTOMER DATA CLEANING REPORT")
    print("=" * 45)
    print(f"Total rows read    : {total}")
    print(f"Valid rows saved   : {len(valid_rows)}")
    print(f"Invalid rows found : {len(skipped_rows)}")

    if skipped_rows:
        print("-" * 45)
        print("Skipped rows:")
        for line_number, reason in skipped_rows:
            print(f"  Line {line_number:<3} -> {reason}")

    print("-" * 45)
    print(f"Clean data saved to: {os.path.relpath(OUTPUT_FILE, BASE_DIR)}")
    print("=" * 45)


def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Input file not found: {INPUT_FILE}")
        return

    rows = read_csv(INPUT_FILE)

    valid_rows = []
    skipped_rows = []

    # Line 1 is the header, so data starts from line 2
    for line_number, row in enumerate(rows, start=2):
        cleaned_row, reason = check_row(row)
        if cleaned_row:
            valid_rows.append(cleaned_row)
        else:
            skipped_rows.append((line_number, reason))

    save_json(valid_rows, OUTPUT_FILE)
    print_summary(len(rows), valid_rows, skipped_rows)


if __name__ == "__main__":
    main()
