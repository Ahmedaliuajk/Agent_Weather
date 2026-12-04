import pandas as pd

# Load the merged historical dataset
df = pd.read_csv("data/historical/historical_merged.csv")

print("=" * 50)
print("Dataset Shape")
print("=" * 50)
print(df.shape)

print("\n")

print("=" * 50)
print("Column Names")
print("=" * 50)
print(df.columns)

print("\n")

print("=" * 50)
print("Data Types")
print("=" * 50)
print(df.dtypes)

print("\n")

print("=" * 50)
print("Missing Values")
print("=" * 50)
print(df.isnull().sum())

print("\n")

print("=" * 50)
print("Statistical Summary")
print("=" * 50)
print(df.describe())