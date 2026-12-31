import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# Display first five records
print(df.head())

# Dataset information
print(df.info())

# Statistical summary
print(df.describe())

# Check missing values
print(df.isnull().sum())

# Generate histograms
df.hist(figsize=(12, 8))
plt.tight_layout()
plt.show()

# Generate correlation heatmap
numeric_df = df.select_dtypes(include="number")

if not numeric_df.empty:
    sns.heatmap(numeric_df.corr(), annot=True)
    plt.title("Correlation Heatmap")
    plt.show()