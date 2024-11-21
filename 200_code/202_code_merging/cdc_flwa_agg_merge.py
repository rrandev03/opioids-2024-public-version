""" Merging for the FL prescription data and cdc population data """

import pandas as pd

# Load the CSV file into a DataFrame
prescrip = pd.read_csv(
    """https://raw.githubusercontent.com/MIDS-at-Duke/opioids-2024-opioids-yurj/refs/heads/main/100_data/102_processed_data/fl_wa_agg_2007_2015.csv?token=GHSAT0AAAAAACWVPASRRJDPTCAY5IW2PBNMZZ63A6Q"""
)
cdc = pd.read_csv(
    """https://raw.githubusercontent.com/MIDS-at-Duke/opioids-2024-opioids-yurj/refs/heads/main/100_data/102_processed_data/cdc_pop_data.csv?token=GHSAT0AAAAAACWVPASQSCK7JBZC2J2KH25EZZ63HZQ"""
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
    .agg({"strength": "sum"})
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

# drop those who are right only to keep prescription data, this means that they did not
merged_pre_cdc = merged_pre_cdc[merged_pre_cdc["_merge"] != "right_only"]

# insert assert statements here to check if the merge was successful
assert len(prescrip_group) == len(
    merged_pre_cdc
), "Prescription data was not merged successfully"

# Save the merged dataframe to a new CSV fil
merged_pre_cdc.to_csv("../../100_data/102_processed_data/cdc_flwa_pop_data.csv", index=False)
