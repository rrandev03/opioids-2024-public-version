""" Merging for just FL prescription data and cdc population data """

import pandas as pd

# Load the CSV file into a DataFrame
prescrip = pd.read_csv(
    "/Users/jw/opioids-2024-opioids-yurj/aggregated_prescription_data_FL_2007_2015.zip"
)
cdc = pd.read_csv(
    "/Users/jw/opioids-2024-opioids-yurj/100_data/102_processed_data/cdc_pop_data.csv"
)

# Clean the Prescription data to deliminate the BUYER_COUNTY column
prescrip["BUYER_COUNTY"] = prescrip["BUYER_COUNTY"].str.split("COUNTY").str[0]

# Clean the Prescription data to make the BUYER_STATE column all uppercase
prescrip["BUYER_COUNTY"] = prescrip["BUYER_COUNTY"].str.upper()

# Clean CDC data to make the County column all uppercase
cdc["county_name"] = cdc["county_name"].str.upper()

# Groupby for Prescription data
prescrip_group = (
    prescrip.groupby(["BUYER_COUNTY", "BUYER_STATE", "Year"])
    .agg({"DOSAGE_UNIT_SUM": "sum"})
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
left_only = merged_pre_cdc[merged_pre_cdc["_merge"] == "left_only"]
print(left_only["BUYER_COUNTY"].unique())


# drop those who are right only to keep prescription data, this means that they did not
# prescription data

# insert assert statements here to check if the merge was successful
# assert len(prescrip_group) == len(merged_pre_cdc), "Prescription data was not merged successfully"

# after merging the dataframes, fill missing values with percetage of death


# Save the merged dataframe to a new CSV file
