import numpy as np
import pandas as pd

# Load historical merged dataset
df = pd.read_csv("data/historical/historical_merged.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

print("Dataset Shape:", df.shape)

print(df.head())

##############################################################

df["hour"] = df["timestamp"].dt.hour

df["day"] = df["timestamp"].dt.day

df["month"] = df["timestamp"].dt.month

df["day_of_week"] = df["timestamp"].dt.dayofweek

df["week_of_year"] = df["timestamp"].dt.isocalendar().week.astype(int)

df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)

# Convert degrees to radians
df["wind_radians"] = np.deg2rad(df["wind_direction"])
df["wind_sin"] = np.sin(df["wind_radians"])

#############################################################

# verification
print(df[[
    "timestamp",
    "hour",
    "day",
    "month",
    "day_of_week",
    "week_of_year",
    "is_weekend"
]].head())

######################################################

# Save processed dataset
df.to_csv(
    "data/processed/features_dataset.csv",
    index=False
)

print("Processed dataset saved successfully!")