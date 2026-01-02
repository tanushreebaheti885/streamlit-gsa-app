import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Mumbai Western Railway Overcrowding", layout="wide")

st.title("🚆 Mumbai Western Railway Overcrowding Analysis")

st.markdown("""
### 🚨 Problem Statement
To identify and address spatiotemporal overcrowding patterns on Mumbai's Western Railway line
to improve commuter safety and scheduling efficiency.

### 📍 Problem Description
Mumbai’s Western Railway line, extending from Churchgate to Dahanu Road, serves around
**26 lakh daily passengers**. Persistent overcrowding at major stations raises safety risks,
contributes to over **1,000 reported accidents annually**, and disrupts scheduling efficiency.

### 🎯 Motivation
Understanding when and where overcrowding occurs is critical for commuter safety and
operational planning. Geospatial visualization enables clearer identification of congestion hotspots.

### 💡 Proposed Solution
This interactive map-based application uses geospatial data to visualize transport locations,
helping identify critical areas that require scheduling and safety interventions.
""")

# Load datasets
transport_df = pd.read_csv("GSA Alternative Public transports.csv")
main_df = pd.read_excel("GSA dataset.xlsx")

transport_type = st.selectbox(
    "Select Transport Type",
    transport_df["Transport Type"].unique()
)

filtered = transport_df[transport_df["Transport Type"] == transport_type]

m = folium.Map(
    location=[filtered["Latitude"].mean(), filtered["Longitude"].mean()],
    zoom_start=11
)

for _, row in filtered.iterrows():
    folium.Marker(
        [row["Latitude"], row["Longitude"]],
        popup=f"{row['Location']} - {row['Transport Type']}",
        icon=folium.Icon(color="red")
    ).add_to(m)

st_folium(m, width=1100, height=500)

st.subheader("📊 Data Preview")
st.dataframe(filtered)

