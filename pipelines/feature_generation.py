import numpy as np
import pandas as pd

df = pd.read_csv("data/processed/features_dataset.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

print("Dataset Shape:", df.shape)
print(df.head())