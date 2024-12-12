# Opioid Control Policy Analysis

## Repository Overview

This repository contains the analysis and code for evaluating the effectiveness of opioid control policies in Florida and Washington. The primary focus is on the impact of these policies on opioid prescriptions and overdose deaths using pre-post and difference-in-differences analytical frameworks.

### Directory Structure

```
Opioid Control Policy Analysis
├── 100_data
│   ├── 101_raw_data
│   │   ├── ag_prescrip (Aggregated prescription data)
│   │   ├── mortality (Mortality statistics by county)
│   │   ├── population (Population estimates)
│   │   └── shipments (Opioid shipment details)
│   ├── 102_processed_data
│       └── (Processed datasets ready for analysis)
├── 200_code
│   ├── 201_cleaning
│   │   └── Scripts for data preprocessing
│   ├── 202_code_merge
│   │   └── Scripts for merging datasets
│   └── 203_code_analysis
│       └── Analytical scripts for pre-post and DiD analyses
├── 300_reports
│   ├── 301_documents
│   │   └── Final report and supporting documents
│   └── 302_figures
│       └── Visualizations and graphs
├── .gitattributes
├── .gitignore
├── PDS_ProjectSummary.pdf
└── README.md
```

## Project Objective

This project evaluates the effectiveness of state-level opioid control policies implemented in:

1. **Florida (2010)**:
   - Policy measures: Pain clinic registration, banning physician dispensing of Schedule II/III drugs, and real-time tracking of prescriptions.
2. **Washington (2012)**:
   - Policy measures: Dosage thresholds and recommendations for alternative pain management strategies.

## Methodology

### Analytical Frameworks

1. **Pre-Post Analysis**:
   - Evaluates variable changes before and after policy implementation.
2. **Difference-in-Differences Analysis (DiD)**:
   - Compares trends in intervention states with control states to account for confounding factors.

### Data Sources

- DEA's ARCOS database for opioid shipments.
- U.S. Vital Statistics for mortality data.
- CDC's Bridged-Race Population Estimates for demographic normalization.

### Key Variables

- **Opioid Shipments**: Morphine Milligram Equivalent (MME) per capita.
- **Mortality Rates**: Unintentional overdose deaths per 1 million people.

## Key Findings

1. **Florida (2010)**:
   - **Pre-Post Analysis**:
     - Decline in overdose mortality rates and opioid shipments.
   - **DiD Analysis**:
     - Significant reduction in mortality compared to control states.
2. **Washington (2012)**:
   - **Pre-Post Analysis**:
     - Decrease in opioid shipments but an increase in overdose deaths.
   - **DiD Analysis**:
     - Moderated upward trend in mortality but no significant reduction in opioid shipments compared to controls.

## Limitations

- Incomplete data for counties with small populations.
- Assumptions of parallel trends in DiD analysis were partially violated.
- Exclusion of synthetic opioids like fentanyl limits current applicability.

## How to Use This Repository

1. **Data Preparation**:
   - Use scripts in `201_cleaning/` to preprocess raw data.
   - Merge datasets using code in `202_code_merge/`.
2. **Analysis**:
   - Run analytical scripts from `203_code_analysis/`.
3. **Generate Reports**:
   - Visualizations are saved in `302_figures/`.
   - Final documents are in `301_documents/`.