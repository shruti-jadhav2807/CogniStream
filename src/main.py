import pandas as pd

# Load dataset
df = pd.read_csv("dataset/developer_activity.csv")

# Display dataset
print("\nCOGNISTREAM DATASET")
print(df)

# Dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Basic statistics
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Average focus score
print("\nAVERAGE FOCUS SCORE:")
print(df["focus_score"].mean())

# DATA CLEANING

print("\n--- DATA CLEANING ---")

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df = df.dropna()

# Save cleaned dataset
df.to_csv("dataset/cleaned_developer_activity.csv", index=False)

print("\nCleaned Dataset:")
print(df)

print("\nData Cleaning Completed Successfully!")

# EXPLORATORY DATA ANALYSIS

import matplotlib.pyplot as plt
import seaborn as sns

print("\n--- EXPLORATORY DATA ANALYSIS ---")

# Focus score distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["focus_score"], bins=10, kde=True)
plt.title("Developer Focus Score Distribution")
plt.xlabel("Focus Score")
plt.ylabel("Frequency")
plt.savefig("screenshots/focus_distribution.png")
plt.show()

# Correlation heatmap

plt.figure(figsize=(10, 6))

numeric_df = df.select_dtypes(include="number")

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Developer Activity Correlation")
plt.tight_layout()

plt.savefig(
    "screenshots/correlation_heatmap.png",
    dpi=300
)

plt.close()

print("Correlation heatmap saved successfully!")
