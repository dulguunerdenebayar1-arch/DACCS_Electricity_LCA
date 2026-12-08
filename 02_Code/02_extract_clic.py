"""
Script: 02_extract_clic.py
Author: Dulguun Erdenebayar

Purpose:
    Extract operational electricity and heat consumption
    from the CLIC DACCS life-cycle inventory.

Source: PSI/CLIC, CC BY 4.0
"""

from pathlib import Path
import pandas as pd
import openpyxl

# 1. Define input and output paths

project_dir = Path(__file__).resolve().parents[1]

input_file = (
    project_dir / "01_Data" / "Raw"
    / "CLIC" / "inventory.xlsx"
)

output_dir = project_dir / "01_Data" / "Processed"
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "daccs_inventory_parameters.csv"

# 2. Read the original Excel inventory

workbook = openpyxl.load_workbook(
    input_file, data_only=True
)

sheet = workbook["clic-44679e748f19"]

# 3. Validate source entries and units

assert sheet["A23"].value == \
    "market group for electricity, medium voltage"

assert sheet["G23"].value == "kilowatt hour"

assert "municipal waste incineration" in sheet["A24"].value

assert sheet["G24"].value == "megajoule"

assert sheet["B10"].value == "kilogram"
assert sheet["B15"].value == 1

# 4. Extract original energy consumption

electricity = float(sheet["B23"].value)
heat = float(sheet["B24"].value)

assert electricity > 0
assert heat > 0

# 5. Convert from kg CO2 to tonne CO2

electricity_per_tonne = electricity * 1000
heat_per_tonne = heat * 1000

# 6. Create processed dataset

df = pd.DataFrame({
    "parameter": [
        "electricity_consumption",
        "heat_consumption"
    ],
    "value": [
        electricity_per_tonne,
        heat_per_tonne
    ],
    "unit": [
        "kWh/t CO2",
        "MJ/t CO2"
    ],
    "source": [
        "CLIC",
        "CLIC"
    ],
    "source_cell": [
        "B23",
        "B24"
    ]
})

# 7. Export processed CSV

df.to_csv(output_file, index=False, encoding="utf-8")

print("All data quality checks passed.")
print("\nExtracted DACCS parameters:")
print(df.to_string(index=False))
print("\nOutput saved to:")
print(output_file)