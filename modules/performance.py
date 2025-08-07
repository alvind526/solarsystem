import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

def calculate_pr():
    st.info("Upload both PVsyst and SCADA CSV files. They must contain a common 'Timestamp' column.")

    col1, col2 = st.columns(2)
    with col1:
        pvsyst_file = st.file_uploader("📁 Upload PVsyst CSV", type="csv", key="pvsyst")
    with col2:
        scada_file = st.file_uploader("📁 Upload SCADA CSV", type="csv", key="scada")

    if pvsyst_file and scada_file:
        try:
            # Read both files
            pvsyst_df = pd.read_csv(pvsyst_file, parse_dates=["Timestamp"])
            scada_df = pd.read_csv(scada_file, parse_dates=["Timestamp"])

            # Merge by Timestamp
            merged = pd.merge(scada_df, pvsyst_df, on="Timestamp", suffixes=("_scada", "_pvsyst"))
            merged.dropna(inplace=True)

            # Calculate PR
            merged['PR'] = merged['Energy_kWh_scada'] / merged['Energy_kWh_pvsyst']

            # Show table
            st.subheader("🔍 PR Table")
            st.dataframe(merged[['Timestamp', 'Energy_kWh_scada', 'Energy_kWh_pvsyst', 'PR']].round(2))

            # Plot
            st.subheader("📉 PR Chart")
            fig, ax = plt.subplots(figsize=(10, 4))
            ax.plot(merged['Timestamp'], merged['PR'], color='green', label='PR')
            ax.axhline(0.9, color='red', linestyle='--', label='Threshold (0.9)')
            ax.set_title("Performance Ratio Over Time")
            ax.set_xlabel("Timestamp")
            ax.set_ylabel("PR")
            ax.legend()
            ax.grid(True)
            st.pyplot(fig)

            # Save to Excel
            output_df = merged[['Timestamp', 'Energy_kWh_scada', 'Energy_kWh_pvsyst', 'PR']]
            output_file = "output/performance_report.xlsx"
            os.makedirs("output", exist_ok=True)
            output_df.to_excel(output_file, index=False)

            # Download button
            with open(output_file, "rb") as f:
                st.download_button("📥 Download PR Report (Excel)", f, file_name="performance_report.xlsx")

        except Exception as e:
            st.error(f"❌ Error: {e}")

