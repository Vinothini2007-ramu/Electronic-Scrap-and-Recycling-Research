# Data Guide

## 1. Raw Secondary Datasets

- `raw/india_national_ewaste_trends.csv` – National e-waste generation and recycling figures from FY 2020-21 to FY 2024-25.
- `raw/statewise_ewaste_recycling.csv` – State-wise quantities processed by registered recyclers for FY 2023-24 and FY 2024-25.
- `raw/statewise_ewaste_generation.csv` – State-wise e-waste generation figures for FY 2023-24 and FY 2024-25, where reported.
- `raw/secondary_source_register.csv` – Government publishers, source references, URLs and interpretation notes.

## 2. Field Survey Templates

- `raw/scrap_dealer_survey_template.csv`
- `raw/recycler_survey_template.csv`

These templates are intentionally empty. Only actual responses collected with consent should be entered. No invented survey responses are included.

## 3. Processed Datasets

The Python analysis generates:

- `processed/national_ewaste_analysis.csv`
- `processed/statewise_ewaste_recycling_cleaned.csv`
- `processed/statewise_ewaste_generation_analysis.csv`

## 4. Important Definitions

- National e-waste generation is estimated using registered producer sales and the average life of notified electrical and electronic equipment.
- State-wise processed quantities represent reported processing by registered recyclers.
- State-wise generation figures cover only the states and years reported in the source.
- Missing values represent unavailable information, not zero.
- The recycling-to-generation ratio is descriptive and is not a verified material recovery rate.

## 5. Data Integrity

This project uses government-published secondary data. Dealer and recycler field surveys have not been conducted for the current analysis. Informal-sector activities may not be fully represented in the available official statistics.