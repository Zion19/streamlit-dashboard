import pandas as pd

def load_data():
    files = [
        "data/ethiopia_clean.csv",
        "data/kenya_clean.csv",
        "data/nigeria_clean.csv",
        "data/tanzania_clean.csv",
        "data/sudan_clean.csv"
    ]

    df_list = []

    for file in files:
        print(file)
        df = pd.read_csv(file)
        df_list.append(df)

    combined_df = pd.concat(df_list, ignore_index=True)

    combined_df["DATE"] = pd.to_datetime(combined_df["DATE"])

    combined_df["YEAR"] = combined_df["DATE"].dt.year

    return combined_df