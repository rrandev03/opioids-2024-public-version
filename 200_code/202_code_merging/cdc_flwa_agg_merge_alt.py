""" Merging for the FL prescription data and cdc population data """

import pandas as pd

# Load the CSV file into a DataFrame
prescrip = pd.read_csv(
    """/Users/jw/opioids-2024-opioids-yurj/100_data/102_processed_data/fl_wa_agg_2007_2015.csv"""
)
cdc = pd.read_csv(
    """/Users/jw/opioids-2024-opioids-yurj/100_data/102_processed_data/cdc_pop_data.csv"""
)

# Clean the Prescription data to deliminate the BUYER_COUNTY column
prescrip["BUYER_COUNTY"] = prescrip["BUYER_COUNTY"].str.split("COUNTY").str[0]

# Clean the Prescription data to make the BUYER_STATE column all uppercase
prescrip["BUYER_COUNTY"] = prescrip["BUYER_COUNTY"].str.upper()

# cleaning for unique cases on prescription data
replacements = {
    "SAINT CLAIR": "ST. CLAIR",
    "SAINT JOHNS": "ST. JOHNS",
    "SAINT LUCIE": "ST. LUCIE",
    "DE SOTO": "DESOTO",
    "DE KALB": "DEKALB",
    "MCKEAN": "MC KEAN",
}

# Update 'location' column
prescrip["BUYER_COUNTY"] = prescrip["BUYER_COUNTY"].replace(replacements)

# Groupby for Prescription data
prescrip_group = (
    prescrip.groupby(["BUYER_COUNTY", "BUYER_STATE", "Year"])
    .agg({"DOSAGE_UNIT": "sum",
          "Dosage_Strength": "sum",
          "CALC_BASE_WT_IN_GM": "sum",
          "morph_strength": "sum",
          "base_weight_strength": "sum",
          })
    .reset_index()
)

# Merge the dataframes
merged_pre_cdc = pd.merge(
    prescrip_group,
    cdc,
    how="outer",
    left_on=["BUYER_COUNTY", "BUYER_STATE", "Year"],
    right_on=["county_name", "state_name", "year"],
    indicator=True,
    validate="1:1",
)

# Check for left_only merges and determine if the merge was successful
left_only = merged_pre_cdc[merged_pre_cdc["_merge"] == "left_only"]
print(left_only["BUYER_COUNTY"].unique())

assert len(left_only) == 0

condition = merged_pre_cdc["_merge"] == "right_only"

# Specify the columns to fill with 0s
columns_to_fill = ["DOSAGE_UNIT", "Dosage_Strength", "CALC_BASE_WT_IN_GM", "morph_strength", "base_weight_strength"]

# Fill the specified columns with 0s where the condition is met
merged_pre_cdc.loc[condition, columns_to_fill] = 0

# insert assert statements here to check if the merge was successful
assert len(cdc) == len(
    merged_pre_cdc
), "Prescription data was not merged successfully"

# Reorder the columns within the dataframe
new_order = ["county_name", "state_name", "year", "DOSAGE_UNIT", "Dosage_Strength", "CALC_BASE_WT_IN_GM", "morph_strength", "base_weight_strength", "Population"]
merged_pre_cdc = merged_pre_cdc[new_order]

merged_pre_cdc.rename(columns={'DOSAGE_UNIT': 'dosage_unit', 'Dosage_Strength': 'dosage_strength', 'CALC_BASE_WT_IN_GM': 'base_weight_gm', "Population": "population"}, inplace=True)

# Save the merged dataframe to a new CSV file
merged_pre_cdc.to_csv("/Users/jw/opioids-2024-opioids-yurj/100_data/102_processed_data/cdc_flwa_pop_data_alt.csv", index=False)
