import pandas as pd

# Load the CSV file into a DataFrame
prescrip = pd.read_csv("../../aggregated_prescription_data_FL_2007_2015.zip")
cdc = pd.read_csv("../../100_data/102_processed_data/cdc_pop_data.csv")

# Clean the Prescription data to deliminate the BUYER_COUNTY column
prescrip["BUYER_COUNTY"] = prescrip["BUYER_COUNTY"].str.split("COUNTY").str[0]

# Clean the Prescription data to lowercase the BUYER_STATE column
prescrip["BUYER_COUNTY"] = prescrip["BUYER_COUNTY"].str.lower()
prescrip["BUYER_COUNTY"] = prescrip["BUYER_COUNTY"].str.capitalize()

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
    how="outer", #is this the right method? should it be outer?
    left_on=["BUYER_COUNTY", "BUYER_STATE", "Year"],
    right_on=["county_name", "state_name", "year"], 
    indicator=True,
    validate="1:1"
)
# insert assert statements here to check if the merge was successful

# Save the merged dataframe to a new CSV file
# merged_pre_cdc.to_csv('../../100_data/102_processed_data/cdc_prescription_data.csv', index=False)
