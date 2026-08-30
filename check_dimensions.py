import pandas as pd
import sys
import os

def check_csv_dimensions(file_path):
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.")
        return

    try:
        # Using pandas for efficiency and easy dimension checking
        df = pd.read_csv(file_path)
        rows, cols = df.shape
        print(f"File: {os.path.basename(file_path)}")
        print(f"Dimensions: {rows} rows x {cols} columns")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_dimensions.py <path_to_csv_file>")
    else:
        check_csv_dimensions(sys.argv[1])
