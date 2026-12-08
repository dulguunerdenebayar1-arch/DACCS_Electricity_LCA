"""
Script: 03_calculate_emissions.py
Author: Dulguun Erdenebayar

Purpose:
    Calculate electricity-related greenhouse gas emissions
    of sorbent-based DACCS for five European countries.

Data sources:
    PSI/CLIC and Ember (CC BY 4.0)
"""

from pathlib import Path
import pandas as pd

# 1. Define file paths

project_dir = Path(__file__).resolve().parents[1]

data_dir = project_dir / "01_Data" / "Processed"

output_dir = project_dir / "03_Results" / "Tables"
output_dir.mkdir(parents=True, exist_ok=True)

# 2. Load processed datasets

ember = pd.read_csv(
    data_dir / "ember_electricity_2024.csv"
)

clic = pd.read_csv(
    data_dir / "daccs_inventory_parameters.csv"
)

# 3. Extract electricity consumption

electricity_row = clic.loc[
    clic["parameter"] == "electricity_consumption"
]

assert len(electricity_row) == 1
assert electricity_row["unit"].iloc[0] == "kWh/t CO2"

electricity = float(electricity_row["value"].iloc[0])

assert electricity > 0

# 4. Combine data and calculate GHG emissions

results = ember[
    ["country", "country_code", "year",
     "emission_factor_gco2e_kwh"]
].copy()

results["electricity_consumption_kwh_tco2"] = electricity

results["ghg_electricity_kgco2e_tco2"] = (
    results["electricity_consumption_kwh_tco2"]
    * results["emission_factor_gco2e_kwh"]
    / 1000
)

# 5. Data quality checks

assert len(results) == 5
assert not results.isnull().any().any()

assert not results.duplicated(
    subset=["country_code", "year"]
).any()

assert (
    results["ghg_electricity_kgco2e_tco2"] >= 0
).all()

print("All data quality checks passed.")

# 6. Export final results

output_file = output_dir / "daccs_ghg_results_2024.csv"

results.to_csv(
    output_file,
    index=False,
    encoding="utf-8"
)

print("\nDACCS electricity-related GHG emissions:")
print(results.to_string(index=False))

print("\nOutput saved to:")
print(output_file)

