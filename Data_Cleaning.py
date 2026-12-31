
import pandas as pd
import numpy as np

# --------------------------------
# 1. Load the original dataset
# --------------------------------

df = pd.read_csv("social media influencers - Tiktok sep 2022.csv")

print("ORIGINAL DATASET")
print(df.head())

# --------------------------------
# 2. Check dataset information
# --------------------------------

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

# --------------------------------
# 3. Check missing values
# --------------------------------

print("\nMissing Values:")
print(df.isnull().sum())

# --------------------------------
# 4. Check duplicate records
# --------------------------------

print("\nDuplicate Records:")
print(df.duplicated().sum())

# --------------------------------
# 5. Remove duplicate records
# --------------------------------

df = df.drop_duplicates()

# --------------------------------
# 6. Handle missing values
# --------------------------------

# Fill missing numerical values with median
numeric_columns = df.select_dtypes(include=np.number).columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# Fill missing categorical values with mode
categorical_columns = df.select_dtypes(
    include=["object", "category"]
).columns

for column in categorical_columns:
    if df[column].isnull().any():
        mode_values = df[column].mode()
        if not mode_values.empty:
            df[column] = df[column].fillna(mode_values[0])

# --------------------------------
# 7. Check missing values again
# --------------------------------

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# --------------------------------
# 8. Check cleaned dataset
# --------------------------------

print("\nCleaned Dataset:")
print(df.head())

print("\nCleaned Dataset Shape:")
print(df.shape)

# --------------------------------
# 9. Save cleaned dataset
# --------------------------------

df.to_csv("cleaned_dataset.csv", index=False)

print("\nData Cleaning Completed Successfully!")

print("Cleaned dataset saved as cleaned_dataset.csv")
