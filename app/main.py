import streamlit as st
import pandas as pd
import plotly.express as px

from utils import load_data

# --------------------------------
# PAGE TITLE
# --------------------------------
st.title("Climate Analysis Dashboard")

# --------------------------------
# LOAD DATA
# --------------------------------
df = load_data()

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------
st.sidebar.header("Filters")

# Country selector
countries = st.sidebar.multiselect(
    "Select Countries",
    options=df["Country"].unique(),
    default=df["Country"].unique()
)

# Year range slider
year_range = st.sidebar.slider(
    "Select Year Range",
    int(df["YEAR"].min()),
    int(df["YEAR"].max()),
    (
        int(df["YEAR"].min()),
        int(df["YEAR"].max())
    )
)

# Variable selector
variable = st.sidebar.selectbox(
    "Select Variable",
    ["T2M", "PRECTOTCORR", "RH2M"]
)

# --------------------------------
# FILTER DATA
# --------------------------------
filtered_df = df[
    (df["Country"].isin(countries)) &
    (df["YEAR"] >= year_range[0]) &
    (df["YEAR"] <= year_range[1])
]

# --------------------------------
# LINE CHART
# --------------------------------
monthly_avg = (
    filtered_df
    .groupby(["YEAR", "Country"])[variable]
    .mean()
    .reset_index()
)

fig = px.line(
    monthly_avg,
    x="YEAR",
    y=variable,
    color="Country",
    title=f"{variable} Trend Over Time"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# SHOW DATA
# --------------------------------
st.subheader("Filtered Dataset")
st.dataframe(filtered_df)