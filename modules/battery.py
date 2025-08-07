import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

def analyze_battery():
    st.info("Upload battery data with columns: Timestamp, SOC, Power_kW")

    battery_file = st.file_uploader("📁 Upload Battery Data CSV", type="csv", key="battery")

    if battery_file:
        try:
            df = pd.read_csv(battery_file, parse_dates=["Timestamp"])
            df.sort_values("Timestamp", inplace=True)
            df.dropna(inplace=True)

            df["Direction"] = np.where(df["Power_kW"] > 0, "Charge", "Discharge")
            df["delta_SOC"] = df["SOC"].diff().fillna(0)

            # Calculate energy in kWh (15-min interval = 0.25 hrs)
            charge_energy = df[df["Power_kW"] > 0]["Power_kW"].sum() * 0.25 / 60
            discharge_energy = df[df["Power_kW"] < 0]["Power_kW"].abs().sum() * 0.25 / 60
            efficiency = (discharge_energy / charge_energy) * 100 if charge_energy > 0 else 0

            st.subheader("🔋 Battery Summary")
            st.write(f"🔼 Total Charge Energy: **{charge_energy:.2f} kWh**")
            st.write(f"🔽 Total Discharge Energy: **{discharge_energy:.2f} kWh**")
            st.write(f"♻️ Round-Trip Efficiency: **{efficiency:.2f}%**")

            # Chart
            st.subheader("📉 SOC Over Time")
            fig, ax = plt.subplots(figsize=(10, 4))
            ax.plot(df["Timestamp"], df["SOC"], color='blue')
            ax.set_title("State of Charge (SOC)")
            ax.set_xlabel("Time")
            ax.set_ylabel("SOC (%)")
            ax.grid(True)
            st.pyplot(fig)

            # Save to Excel
            output_df = df[["Timestamp", "SOC", "Power_kW", "Direction", "delta_SOC"]]
            output_file = "output/battery_report.xlsx"
            os.makedirs("output", exist_ok=True)
            output_df.to_excel(output_file, index=False)

            # Download
            with open(output_file, "rb") as f:
                st.download_button("📥 Download Battery Report (Excel)", f, file_name="battery_report.xlsx")

        except Exception as e:
            st.error(f"❌ Error: {e}")
