import os

print(os.getcwd())
print(os.listdir())
import pandas as pd

# Read CSV file
df = pd.read_csv("names.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Display last 5 rows
print("\nLast 5 Rows:")
print(df.tail())

# Display data types
print("\nData Types:")
print(df.dtypes)

# Summary statistics for numeric columns
print("\nSummary Statistics:")
print(df.describe())

# Mean Age
print("\nAverage Age:")
print(df["Age"].mean())

# Filter rows where Age > 21
filtered_data = df[df["Age"] > 21]

print("\nFiltered Data (Age > 21):")
print(filtered_data)

# Select specific columns
print("\nSelected Columns:")
print(df[["Name", "City"]])

# Slice first 3 rows
print("\nFirst 3 Rows:")
print(df.iloc[:3])

# Save filtered data
filtered_data.to_csv("filtered_names.csv", index=False)

print("\nFiltered data saved as filtered_names.csv")