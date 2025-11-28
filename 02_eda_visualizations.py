
"""
02 - EDA & Interactive Visual Analytics (static plots)
- Loads data/cleaned_data.csv and produces example charts saved to outputs/
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)

def load_data():
    return pd.read_csv("data/cleaned_data.csv")

def basic_eda(df):
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print(df.describe(include='all').transpose().head())

def plot_examples(df):
    # Example: distribution of a numeric column
    num_cols = df.select_dtypes(include=['float','int']).columns.tolist()
    if num_cols:
        col = num_cols[0]
        plt.figure(figsize=(8,4))
        sns.histplot(df[col].dropna(), kde=True)
        plt.title(f"Distribution: {col}")
        plt.savefig(os.path.join(OUT, f"dist_{col}.png"))
        plt.close()
    # Example: countplot of top categorical
    cat_cols = df.select_dtypes(include=['object']).columns.tolist()
    if cat_cols:
        c = cat_cols[0]
        top = df[c].value_counts().nlargest(20)
        plt.figure(figsize=(10,5))
        sns.barplot(y=top.index, x=top.values)
        plt.title(f"Top categories: {c}")
        plt.savefig(os.path.join(OUT, f"top_{c}.png"))
        plt.close()

if __name__ == "__main__":
    df = load_data()
    basic_eda(df)
    plot_examples(df)
