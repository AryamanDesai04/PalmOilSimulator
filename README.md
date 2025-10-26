# AI-Powered Import Impact Simulator for Palm Oil Tariffs

## Overview
This repository contains the code, prototype, and resources for the **AI-Powered Import Impact Simulator**, developed for the **Smart India Hackathon 2025**.  
The simulator forecasts the impact of varying **crude palm oil (CPO) tariffs** on:

- Farmer incomes
- Domestic edible oil prices
- Import volumes
- Regional production trends

It supports **multi-scenario analysis** (Realistic, Optimistic, Pessimistic) and generates **visual outputs** such as dashboards, heatmaps, and trend graphs.

## Project Structure
PalmOilSimulator/
│
├── src/
│   ├── ai_engine/              # ML models & scenario simulation
│   ├── dashboard/              # Streamlit frontend
│   ├── simulator/              # Tariff simulation logic
│   └── utils/                  # Data processing & helper functions
│
├── data/                       # Sample CSV / datasets
├── prototype_images/           # Screenshots of dashboards and charts
├── requirements.txt            # Python dependencies
└── README.md

````

---

# Prototype Images
The 'prototype images' showcase the simulator’s functionality and outputs:

- "Dashboard Overview:" Farmer income, domestic price, import volume trends
- "Regional Comparison Heatmap:" Visualize average metrics across regions
- "Scenario Types:" Realistic, Optimistic, Pessimistic comparison charts
- "Aggregated Metrics:" Average farmer income, domestic price index, and import volume



## How to Run

1. Clone the repository:
```bash
git clone <repository_url>
````

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit dashboard:

```bash
streamlit run src/dashboard/app.py
```

---

## References

* [Ministry of Agriculture & Farmers Welfare - India](https://agricoop.nic.in)
* [Directorate of Oil Palm Development](http://www.oilpalmindia.org)
* [Food and Agriculture Organization (FAO) - Palm Oil Data](https://www.fao.org/faostat/en/#data/)

---

## Notes for Evaluators

* The dashboard is **fully functional** with sample data.
* All prototype screenshots are **available in the `prototype_images` folder**.
* Multi-scenario analysis allows **real-time policy impact simulation**.
* **Core Innovation:** AI-driven tariff impact prediction and scenario simulation for policymaking.

```

