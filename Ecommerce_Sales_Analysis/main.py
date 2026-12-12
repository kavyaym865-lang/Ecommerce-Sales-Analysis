
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv(
    "Dataset/Sample - Superstore.csv",
    encoding="latin1"
)

print("========== DATA INSPECTION ==========")

# 1. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 3. Remove exact duplicate records
df = df.drop_duplicates()

# 4. Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], errors="coerce"
)

# 5. Check data types
print("\nUpdated Data Types:")
print(df.dtypes)

# 6. Check numerical statistics
print("\nDescriptive Statistics:")
print(df.describe())

# 7. Save cleaned dataset
df.to_csv(
    "Dataset/cleaned_superstore.csv",
    index=False
)

print("\n========== CLEANING COMPLETED ==========")
print("Final Dataset Shape:", df.shape)
print("Cleaned dataset saved successfully!")