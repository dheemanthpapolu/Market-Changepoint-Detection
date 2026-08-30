import pandas as pd
import os

# 1. Define your file path here
file_path = '/Users/dheemanthpapolu/Desktop/DEP/Auction/1.Auction_Zscore/Auction_Zscore_Training/Train_Dst_Auction_ZScore_CF_1.csv'

def check_dimensions(path):
    if not os.path.exists(path):
        print(f"Error: File '{path}' does not exist.")
        return

    try:
        # Since I converted the files to CSV earlier, the separator is now a comma (',').
        # Using sep='\s+' was for the original space-separated .txt files.
        df = pd.read_csv(path) # Default separator is comma
        
        rows, cols = df.shape
        print(f"File: {os.path.basename(path)}")
        print(f"Dimensions: {rows} rows x {cols} columns")
        
        # Quick preview of the first few rows
        print("\nFirst 5 rows:")
        print(df.head())
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # 2. Run the function
    check_dimensions(file_path)
