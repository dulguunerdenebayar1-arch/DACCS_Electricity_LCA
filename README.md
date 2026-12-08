# Influence of Electricity Supply on the Life-Cycle Climate Impact of Direct Air Carbon Capture and Storage in Europe

## Project Information

- Author: Dulguun Erdenebayar
- Institution: TU Wien
- Research domain: Chemical Engineering and Life-Cycle Assessment
- Reference year: 2024

## Project Overview

This study investigates the influence of national electricity
generation carbon intensity on the electricity-related
greenhouse gas (GHG) emissions of a representative
sorbent-based direct air carbon capture and storage (DACCS)
system.

The analysis considers Austria, Germany, France, Poland
and Sweden. The DACCS technology and assumed waste-heat
supply remain constant across all scenarios.

The functional unit is one tonne of atmospheric CO2
captured and sent to storage.

The study represents a screening-level LCA sensitivity
analysis rather than a comprehensive life-cycle assessment.

## Data Sources

Two external datasets are reused:

1. Paul Scherrer Institute (PSI) – CLIC life-cycle
   inventory database.
   https://clic.psi.ch/

2. Ember – Yearly Electricity Data.
   https://ember-energy.org/data/yearly-electricity-data/

Both datasets are licensed under CC BY 4.0.

Detailed source information, attribution and licensing
conditions are provided in [the raw data README](01_Data/Raw/README.md).

## Project Structure

| Directory | Description |
|---|---|
| 01_Data/Raw | Original external datasets |
| 01_Data/Processed | Extracted and standardised datasets |
| 02_Code | Python processing and analysis scripts |
| 03_Results/Tables | Final numerical results |
| 03_Results/Figures | Generated scientific figures |
| 04_Documentation | Supporting research documentation |

## Computational Environment

The analysis was conducted using:

- Python 3.12.16
- pandas 3.1.2
- openpyxl
- matplotlib
- Conda
- Visual Studio Code
- macOS

Software dependencies are documented in environment.yml.

## Reproduction Instructions

Clone the repository:

    git clone https://github.com/dulguunerdenebayar1-arch/DACCS_Electricity_LCA.git

Navigate to the project directory:

    cd DACCS_Electricity_LCA

Create and activate the computational environment:

    conda env create -f environment.yml
    conda activate daccs-lca

Execute the following scripts in order from the project
root directory:

    python 02_Code/01_filter_ember.py
    python 02_Code/02_extract_clic.py
    python 02_Code/03_calculate_emissions.py
    python 02_Code/04_visualise_results.py

The processed datasets, numerical results and figures
are automatically generated in their designated directories.

## Data Processing Workflow

| Script | Description |
|---|---|
| 01_filter_ember.py | Filter and standardise 2024 electricity data for five European countries |
| 02_extract_clic.py | Extract DACCS electricity and heat consumption from the original inventory |
| 03_calculate_emissions.py | Combine processed datasets and calculate electricity-related GHG emissions |
| 04_visualise_results.py | Generate comparative scientific figures |

The original external datasets remain unmodified.
All transformations are performed programmatically.

## Calculation Methodology

Electricity-related GHG emissions are calculated as:

GHG_el = E_DACCS × EF / 1000

Where:

- GHG_el: electricity-related emissions (kg CO2-eq/t CO2 captured)
- E_DACCS: specific electricity consumption (kWh/t CO2 captured)
- EF: electricity emission factor (g CO2-eq/kWh)

The specific electricity consumption is obtained from
the CLIC inventory and remains constant at 700 kWh/t CO2
across all scenarios.

## Data Quality

Automated quality checks are implemented in the
Python scripts to verify:

- Completeness of selected country records.
- Absence of missing values.
- Absence of duplicate country-year records.
- Consistency of extracted inventory units.
- Non-negative emission factors and calculated emissions.

All implemented quality checks passed successfully.

## Results

| Country | Emission factor (g CO2-eq/kWh) | Electricity-related GHG emissions (kg CO2-eq/t CO2) |
|---|---:|---:|
| Austria | 103.457 | 72.420 |
| France | 40.337 | 28.236 |
| Germany | 339.873 | 237.911 |
| Poland | 608.464 | 425.925 |
| Sweden | 34.894 | 24.426 |

### Electricity Generation Emission Intensity

![Electricity emission intensity](03_Results/Figures/electricity_emission_intensity_2024.png)

### Electricity-Related GHG Emissions

![DAC electricity-related emissions](03_Results/Figures/daccs_electricity_ghg_2024.png)

## Discussion

The results demonstrate a substantial influence of national
electricity generation carbon intensity on the operational
electricity-related GHG emissions of DAC.

Poland exhibits the highest electricity-related emissions,
followed by Germany, Austria, France and Sweden.

Under identical technological assumptions, the electricity-
related emissions of the Polish scenario are approximately
17.4 times higher than those of the Swedish scenario.

## Limitations

The analysis quantifies only the contribution associated
with the explicitly modelled operational electricity demand.

Heat supply, sorbent production, infrastructure, compression,
transportation and geological storage are not explicitly
evaluated in the emission calculations.

National annual electricity generation emission factors
are used as a proxy for electricity supply and do not
necessarily represent consumption-based, marginal or
site-specific electricity emission intensities.

The results should therefore not be interpreted as total
life-cycle GHG emissions or net carbon removal.

## Version Control

Git and GitHub are used to track changes to the source
code, datasets and research documentation.

Original datasets are preserved separately from processed
and generated research data.

## Licensing

- **External datasets:** CC BY 4.0, with attribution to PSI/CLIC and Ember.
- **Processed datasets, calculated results and figures:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Python source code:** [MIT License](LICENSE).

Detailed source attribution and original dataset licensing information are provided in [the raw data README](01_Data/Raw/README.md).

Third-party materials remain subject to their respective licensing conditions.

## Project Status

Computational analysis completed.
Research data documentation and publication in progress.
