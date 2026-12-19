import pandas as pd
import glob
import os

print("Day 1: Data Ingestion Started")

# 10 CSV files load cheyadam
csv_files = glob.glob('data/raw/*.csv')
print(f"Total CSV files: {len(csv_files)}")

for file in csv_files:
    print("\n" + "="*50)
    print(f"FILE: {file}")
    df = pd.read_csv(file)
    print(f"Shape (Rows, Cols): {df.shape}")
    print("Columns & Types:")
    print(df.dtypes)
    print("First 3 Rows:")
    print(df.head(3))
    print(f"Missing Values Total: {df.isnull().sum().sum()}")

print("\nDay 1: Data ingestion complete")
