import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#load and clean function
def load_data(file_path):
    df = pd.read_csv(file_path)
    return df

#Missing value handling
def clean_missing(df, weather_cols=None, threshold=0.7):
    if weather_cols:
        df[weather_cols] = df[weather_cols].ffill()
    
    df = df.dropna(thresh=int(df.shape[1] * threshold))
    return df

#Monthly aggregation
def monthly_avg(df, date_col, value_col):
    df[date_col] = pd.to_datetime(df[date_col])
    return df.set_index(date_col).resample("ME")[value_col].mean()

#Line chart
def plot_line(series, title):
    plt.figure(figsize=(10,4))
    plt.plot(series.index, series.values)
    plt.title(title)
    plt.show()

#Histogram
def plot_hist(df, col, log=False):
    plt.figure(figsize=(8,4))
    
    if log:
        data = np.log1p(df[col])
    else:
        data = df[col]

    plt.hist(data, bins=50)
    plt.title(f"Histogram of {col}")
    plt.show()
    
#Scatter
def plot_scatter(df, x, y, size=None):
    plt.figure(figsize=(6,5))
    
    if size:
        plt.scatter(df[x], df[y], s=df[size], alpha=0.4)
    else:
        plt.scatter(df[x], df[y], alpha=0.5)

    plt.xlabel(x)
    plt.ylabel(y)
    plt.show()