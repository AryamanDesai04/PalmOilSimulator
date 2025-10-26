import os
import sys
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Add project root for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.utils.data_processing import load_and_clean_data, generate_dummy_data
from src.simulator.tariff_simulator import TariffSimulator

# Streamlit configuration
st.set_page_config(page_title="Palm Oil Tariff Simulator", layout="wide")
st.title("🌴 AI-Powered Palm Oil Tariff Impact Simulator")

# Data load
data_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/palm_oil_data.csv"))
df = load_and_clean_data(data_file)

# Sidebar controls
st.sidebar.header("Simulation Controls")
tariff_change = st.sidebar.slider("Tariff Change (%)", -20, 20, 0)
scenario_type = st.sidebar.selectbox("Scenario Type", ["optimistic", "realistic", "pessimistic"])
regen = st.sidebar.button("🔄 Regenerate Dummy Data")

if regen:
    df = generate_dummy_data()
    st.success("Dummy data regenerated successfully!")

# Simulation engine
simulator = TariffSimulator(df)
results = simulator.run_scenario(tariff_change, scenario_type)
results_df = pd.DataFrame(results)

# --- VISUALS ---
st.subheader(f"📈 Simulation Results — Scenario: {scenario_type.capitalize()} | Tariff Change: {tariff_change}%")

# Summary stats
col1, col2, col3 = st.columns(3)
col1.metric("Avg Farmer Income", f"₹{results_df['farmer_income'].mean():,.0f}")
col2.metric("Avg Domestic Price Index", f"{results_df['domestic_price'].mean():.2f}")
col3.metric("Avg Import Volume", f"{results_df['import_volume'].mean():,.0f}")

# Regional Trends — Interactive
st.markdown("### 🌍 Regional Trends")
tab1, tab2, tab3 = st.tabs(["Farmer Income", "Domestic Price", "Import Volume"])

with tab1:
    fig1 = px.line(results_df, x="date", y="farmer_income", color="region", title="Farmer Income Over Time")
    st.plotly_chart(fig1, use_container_width=True)

with tab2:
    fig2 = px.line(results_df, x="date", y="domestic_price", color="region", title="Domestic Price Index Over Time")
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    fig3 = px.area(results_df, x="date", y="import_volume", color="region", title="Import Volume Trends")
    st.plotly_chart(fig3, use_container_width=True)

# Heatmap for quick comparison
st.markdown("### 🔥 Regional Comparison Heatmap")
pivot = results_df.pivot_table(index="region", values=["farmer_income", "domestic_price", "import_volume"], aggfunc="mean").reset_index()
fig_heat = px.imshow(
    pivot.set_index("region").T,
    text_auto=True,
    aspect="auto",
    color_continuous_scale="Viridis",
    title="Regional Averages (Heatmap View)"
)
st.plotly_chart(fig_heat, use_container_width=True)

# Download option
csv = results_df.to_csv(index=False).encode("utf-8")
st.download_button("📥 Download Simulation Results (CSV)", data=csv, file_name="simulation_results.csv", mime="text/csv")

st.markdown("---")
st.caption("Developed by Aryaman Desai | Powered by AI | MediSphere Labs Initiative")
