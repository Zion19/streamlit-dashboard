import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

#Data loading and data parsing
#1
def load_data(file_path):
    df = pd.read_csv(file_path)
    
    return df
#2

def clean_missing(df, cols=None, method="mean"):
    # If no columns provided, use all columns
    if cols is None:
        cols = df.columns

    # Find missing values
    missing = df[cols].isnull().sum()

    # Keep only columns with missing values
    missing = missing[missing > 0]

    if missing.empty:
        print("No missing values found.")
        return df

    print("Missing values found:")
    print(missing)

    # Clean missing values
    for col in missing.index:

        if method == "mean":
            df[col] = df[col].fillna(df[col].mean())

        elif method == "median":
            df[col] = df[col].fillna(df[col].median())

        elif method == "ffill":
            df[col] = df[col].fillna(method="ffill")

    print("Missing values cleaned.")

    return df
    
    
#summary stats and missing-value analysis
