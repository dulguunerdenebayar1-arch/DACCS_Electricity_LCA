"""
Script: 01_filter_ember.py
Author: Dulguun Erdenebayar

Purpose:
    Extract and standardise national electricity generation
    emission factors for five European countries in 2024.

Data source:
    Ember – Yearly Electricity Data
    License: CC BY 4.0
"""

from pathlib import Path
import pandas as pd

# 1. Define input and output paths

project_dir = Path(__file__).resolve().parents[1]

input_file = (
    project_dir
    / "01_Data"
    / "Raw"
    / "Ember"
    / "release_generation_yearly_lower.csv"
)

output_dir = project_dir / "01_Data" / "Processed"

output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "ember_electricity_2024.csv"

# 2. Load original dataset

df = pd.read_csv(input_file)

print("Original dataset dimensions:", df.shape)

# 3. Define research scope

countries = ["AUT", "DEU", "FRA", "POL", "SWE"]
reference_year = 2024

# 4. Filter relevant records

filtered_df = df.loc[
    (df["Year"] == reference_year)
    & (df["ISO 3 code"].isin(countries))
    & (df["Area type"] == "Country or economy")
    & (df["Electricity source"] == "Total generation")
].copy()

# 5. Select relevant variables

selected_columns = [
    "Area",
    "ISO 3 code",
    "Year",
    "Generation (TWh)",
    "Emissions (MtCO2e)",
    "Emissions intensity (gCO2e/kWh)"
]

filtered_df = filtered_df[selected_columns].copy()

# 6. Standardise variable names

filtered_df = filtered_df.rename(columns={
    "Area": "country",
    "ISO 3 code": "country_code",
    "Year": "year",
    "Generation (TWh)": "generation_twh",
    "Emissions (MtCO2e)": "emissions_mtco2e",
    "Emissions intensity (gCO2e/kWh)":
        "emission_factor_gco2e_kwh"
})

filtered_df = filtered_df.sort_values(
    "country"
).reset_index(drop=True)

# 7. Data quality checks

assert len(filtered_df) == len(countries), \
    "Unexpected number of records."

assert set(filtered_df["country_code"]) == set(countries), \
    "Missing or unexpected countries."

assert not filtered_df.isnull().any().any(), \
    "Missing values detected."

assert not filtered_df.duplicated(
    subset=["country_code", "year"]
).any(), "Duplicate country-year records detected."

assert (
    filtered_df["emission_factor_gco2e_kwh"] >= 0
).all(), "Negative emission factors detected."

print("All data quality checks passed.")

# 8. Export processed dataset

filtered_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8"
)

print("\nProcessed dataset dimensions:", filtered_df.shape)

print("\nProcessed dataset:")
print(filtered_df.to_string(index=False))

print("\nOutput saved to:")
print(output_file)
