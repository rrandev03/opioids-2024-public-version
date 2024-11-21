import pandas as pd
import numpy as np

pd.set_option("mode.copy_on_write", True)

vitality_all = pd.read_csv("../../US_VitalStatistics2007_2015Filtered.csv")
vitality_all.head()

pop = pd.read_csv("../../100_data/102_processed_data/cdc_pop_data.csv")
pop.head()

# Clean the Prescription data to deliminate the BUYER_COUNTY column
vitality_all["County"] = vitality_all["County"].str.split("County").str[0]

# Clean the Prescription data to make the BUYER_STATE column all uppercase
vitality_all["County"] = vitality_all["County"].str.upper()

vitality_all.head()
pop.head()

vitality_grouped = vitality_all.groupby(["County", "State", "Year"]).agg({"Deaths": "sum"}).reset_index()

merged_mort_cdc = pd.merge(
    vitality_grouped,
    pop,
    how="outer",
    left_on=["County", "State", "Year"],
    right_on=["county_name", "state_name", "year"],
    indicator=True,
    validate="1:1",
)

left_only = merged_mort_cdc[merged_mort_cdc["_merge"] == "left_only"]
print(left_only)