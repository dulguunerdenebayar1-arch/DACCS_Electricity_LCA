"""
Script: 04_visualise_results.py
Author: Dulguun Erdenebayar

Purpose:
    Visualise electricity emission intensities and
    electricity-related GHG emissions of DAC operation.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Define file paths

project_dir = Path(__file__).resolve().parents[1]

input_file = (
    project_dir / "03_Results" / "Tables"
    / "daccs_ghg_results_2024.csv"
)

output_dir = project_dir / "03_Results" / "Figures"
output_dir.mkdir(parents=True, exist_ok=True)

# 2. Load final results

df = pd.read_csv(input_file)

# 3. Figure 1: Electricity emission intensity

fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.bar(
    df["country"],
    df["emission_factor_gco2e_kwh"],
    color="steelblue",
    edgecolor="black"
)

ax.set_title(
    "Electricity Generation Emission Intensity (2024)"
)

ax.set_ylabel("Emission intensity (g CO$_2$-eq/kWh)")
ax.set_xlabel("Country")
ax.set_ylim(bottom=0, top=700)

ax.bar_label(bars, fmt="%.1f", padding=3)

ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

fig.tight_layout()

fig.savefig(
    output_dir / "electricity_emission_intensity_2024.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# 4. Figure 2: Electricity-related GHG emissions

fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.bar(
    df["country"],
    df["ghg_electricity_kgco2e_tco2"],
    color="seagreen",
    edgecolor="black"
)

ax.set_title("Electricity-Related GHG Emissions of DAC Operation")

ax.set_ylabel(
    "GHG emissions (kg CO$_2$-eq/t CO$_2$ captured)"
)

ax.set_xlabel("Country")
ax.set_ylim(bottom=0, top=500)

ax.bar_label(bars, fmt="%.1f", padding=3)

ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

fig.tight_layout()

fig.savefig(
    output_dir / "daccs_electricity_ghg_2024.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Both figures successfully generated.")
print("Output directory:")
print(output_dir)
