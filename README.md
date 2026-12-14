# Electronic Scrap and Recycling Research

A Python-based data analysis and research project investigating electronic waste (e-waste) generation, collection, recycling and processing in India.

The project examines:
- National e-waste generation trends.
- National recycling trends.
- State-wise e-waste generation.
- State-wise e-waste quantities processed by registered recyclers.
- Opportunities and challenges in responsible e-waste management.

## Research Objectives

1. Study the growth of electronic waste generation in India.
2. Analyse the relationship between e-waste generation and recycling.
3. Compare state-wise e-waste generation wherever data is available.
4. Examine state-wise e-waste processing by registered recyclers.
5. Identify data gaps and limitations in the available government statistics.

## Data Sources

The project uses secondary data from official government publications.

1. **Ministry of Environment, Forest and Climate Change:** Rajya Sabha Unstarred Question 525, answered on 04-Dec-2025. National e-waste generation and recycling data from FY 2020-21 to FY 2024-25.

2. **Press Information Bureau:** State-wise registered recycler information and e-waste processing quantities for FY 2023-24 and FY 2024-25, published on 24-Jul-2025.

3. **Central Pollution Control Board:** State-wise e-waste generation information from a report submitted before the National Green Tribunal.

4. **CPCB E-Waste EPR Portal:** Information about the E-Waste (Management) Rules, 2022, and Extended Producer Responsibility.

5. **Tamil Nadu Pollution Control Board:** Tamil Nadu e-waste information and annual reports.

Full source references are available in:

`data/raw/secondary_source_register.csv`

## Project Methodology

1. Collect official government datasets.
2. Load and inspect the datasets using Python and Pandas.
3. Handle missing values without treating them as zero.
4. Calculate national recycling-to-generation ratios.
5. Analyse state-wise generation and recycling data.
6. Generate graphical visualisations using Matplotlib.
7. Export processed datasets and an analysis summary.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- CSV datasets

## Setup and Execution

### Requirements

- Python 3.10 or later
- VS Code or another Python editor

### Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Windows:

```bash
.venv\Scripts\activate
```

For Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

## Key Research Findings

The latest national data analysed in this project reports:

- E-waste generation: 1,397,955.59 MT.
- E-waste recycling: 1,159,228.24 MT.
- Recycling-to-generation ratio: 82.92%.

The analysis also includes:

- 18 states/UTs with reported recycling data for FY 2024-25.
- 11 states/UTs with reported generation data for FY 2024-25.

## Generated Visualisations

The project generates four graphs:

1. `india_ewaste_generation_vs_recycling.png`
2. `national_recycling_share.png`
3. `statewise_ewaste_generation_2024_25.png`
4. `statewise_ewaste_processed_2024_25.png`

Location:

`outputs/plots/`

## Processed Datasets

The project generates three processed datasets:

1. `national_ewaste_analysis.csv`
2. `statewise_ewaste_generation_analysis.csv`
3. `statewise_ewaste_recycling_cleaned.csv`

Location:

`data/processed/`

## Reports

The analysis summary is generated at:

`outputs/reports/analysis_summary.txt`

## Field Survey Status

Scrap dealer and recycler questionnaires are included in the project.

However, no actual field survey responses have been collected or included in the current analysis. The questionnaires are provided for future research, and no fabricated responses are used.

## Research Limitations

- National generation figures are estimates based on registered producer sales and the average life of notified electrical and electronic equipment.
- State-wise generation data is available only for the states and years reported in the source.
- State-wise recycling figures represent quantities processed by registered recyclers.
- Informal-sector recycling and unregistered activities may not be fully represented.
- The recycling-to-generation ratio should not be interpreted as a verified material recovery rate.
- Missing values represent unavailable information, not zero generation or recycling.

## Conclusion

This project provides a government-data-based analysis of electronic waste generation and recycling in India. It combines national trends, state-wise comparisons, graphical visualisations and processed datasets to support research into responsible electronic waste management.