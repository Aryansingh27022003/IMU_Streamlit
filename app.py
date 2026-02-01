import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="IMU Visualization", layout="wide")

st.title("IMU Sensor Data Visualization – Nicla Vision")

st.write(
    "This application visualizes accelerometer and gyroscope data "
    "collected using the Nicla Vision board."
)

# Upload CSV
file = st.file_uploader("Upload IMU CSV file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

    st.subheader("Data Preview")
    st.dataframe(df.head())

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Accelerometer Signals")
        fig1, ax1 = plt.subplots()
        ax1.plot(df["ax"], label="Ax")
        ax1.plot(df["ay"], label="Ay")
        ax1.plot(df["az"], label="Az")
        ax1.set_xlabel("Samples")
        ax1.set_ylabel("Acceleration")
        ax1.legend()
        st.pyplot(fig1)

    with col2:
        st.subheader("Gyroscope Signals")
        fig2, ax2 = plt.subplots()
        ax2.plot(df["gx"], label="Gx")
        ax2.plot(df["gy"], label="Gy")
        ax2.plot(df["gz"], label="Gz")
        ax2.set_xlabel("Samples")
        ax2.set_ylabel("Angular Velocity")
        ax2.legend()
        st.pyplot(fig2)
