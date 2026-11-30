import os
import csv

# 1. Wrap the file opening in try/except FileNotFoundError. If the file is missing, 
# print an error message and stop.
try:
    if os.path.exists("../data/messy_data.csv"):
        print("../data/expenses.csv found")
        print()
except FileNotFoundError:
    print("File not found.")
    print()
    exit()
# 2. Read the file with csv.DictReader.
with open("../data/messy_data.csv", "r") as file:
    reader = list(csv.DictReader(file))

    valid_rows = []
    skipped_details = []
    skipped_rows = 0
    attempted_rows = 0
    parsed_rows = 0

    # 3. Process each row inside a try/except block. ... 
    for line_number, row in enumerate(reader, start=2):
        #print("whats inside reader: ", reader)
        attempted_rows =+ 1

        if None in row:
            skipped_rows += 1
            skipped_details.append(f"Row {line_number}: extra column detected - skipped.")
            continue

        try:
            clean_row = {
                'name' : row['name'],
                'category' : row['category'],
                'amount' : float(row['amount']),
            }
            valid_rows.append(clean_row)
            parsed_rows =+ 1
        except ValueError:
            skipped_rows += 1
            skipped_details.append(f" Row {line_number}: ValueError - could not convert '{row['amount']}' to float")

    print("=== CSV Report ===")
    print(f"Rows attempted:  {attempted_rows:>3}")
    print(f"Rows parsed:     {parsed_rows:>}3")
    print(f"Rows Skipped:    {skipped_rows:>3}")     

    print()
    print("Skipped rows: ")
    for detail in skipped_details:
        print(f"Rows skipped: {detail}")

    #name,category,amount
    print()
    print(f"Clean data: ")
    for row in valid_rows:
        print(f"  {row['name']} | {row['category']} | ${row['amount']:.2f}")
    
# 4. Collect successfully parsed rows into a list of dictionaries.

# 5. Print a summary at the end: