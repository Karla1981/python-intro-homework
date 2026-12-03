# Handle a missing file
missing_file = "../data/missing.txt"
try:
    with open(missing_file, "r") as f:
        content = f.read()
    print("File read successfully.")
except FileNotFoundError:
    print(f"Error: '{missing_file}' was not found. Please check the file path and try again.")
    