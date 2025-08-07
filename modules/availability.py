
import streamlit as st
import pandas as pd
import os

def analyze_availability():
    st.info("Upload SCADA file with columns: Timestamp, Inverter, Available (1 or 0)")

    scada_file = st.file_uploader("📁 Upload SCADA Availability CSV", type="csv", key="availability")

    if scada_file:
        try:
            df = pd.read_csv(scada_file, parse_dates=["Timestamp"])
            df.dropna(inplace=True)

            # Sidebar: Select inverters
            inverters = df['Inverter'].unique()
            selected = st.sidebar.multiselect("🔧 Select Inverter(s)", inverters, default=list(inverters))
            df = df[df['Inverter'].isin(selected)]

            # Extract date
            df['Date'] = df['Timestamp'].dt.date

            # Group by inverter + date and calculate availability %
            summary = df.groupby(['Inverter', 'Date'])['Available'].mean().reset_index()
            summary['Availability (%)'] = (summary['Available'] * 100).round(2)

            st.subheader("📅 Daily Availability Report")
            st.dataframe(summary[['Inverter', 'Date', 'Availability (%)']])

            st.subheader("⚠️ Below 90% Availability")
            low = summary[summary['Availability (%)'] < 90]
            st.dataframe(low)

            # Save to Excel
            output_file = "output/availability_report.xlsx"
            os.makedirs("output", exist_ok=True)
            summary.to_excel(output_file, index=False)

            # Download
            with open(output_file, "rb") as f:
                st.download_button("📥 Download Availability Report (Excel)", f, file_name="availability_report.xlsx")

        except Exception as e:
            st.error(f"❌ Error: {e}")
