import pandas as pd

fldataset = pd.read_csv(
    "/Users/jw/opioids-2024-opioids-yurj/100_data/102_processed_data/archives/cdc_flpop_data.csv"
)
wadataset = pd.read_csv(
    "/Users/jw/opioids-2024-opioids-yurj/100_data/102_processed_data/archives/cdc_wapop_data.csv"
)
wadataset = wadataset.dropna(subset=["DOSAGE_UNIT_SUM"]).dropna()
aggdataset = pd.read_csv(
    "/Users/jw/opioids-2024-opioids-yurj/100_data/102_processed_data/cdc_flwa_pop_data.csv"
)

print(f"The number of observations in the FL dataset is {len(fldataset)}")
print(fldataset["state_name"].unique())
print(f"The number of observations in the WA dataset is {len(wadataset)}")
print(wadataset["state_name"].unique())
print(
    f"The number of observations in both datasets is {len(fldataset) + len(wadataset)}"
)

wastates = ["ID", "CO", "PA", "WA", "OR", "MT"]
flstates = ["SC", "MS", "FL", "NC", "GA", "AL"]
print(
    f'The number of observations in the aggregated dataset for FL is {aggdataset["state_name"].isin(flstates).sum()}'
)

print(
    f'The number of observations in the aggregated dataset for WA is {aggdataset["state_name"].isin(wastates).sum()}'
)
print(f"The number of observations in the aggregated datasets is {len(aggdataset)}")

yanlin = pd.concat([fldataset, wadataset])
yanlin = yanlin.drop(columns="_merge")
yrdataset = pd.merge(
    yanlin,
    aggdataset,
    on=["BUYER_COUNTY", "BUYER_STATE", "Year"],
    how="outer",
    indicator="exists",
    validate="1:1",
)
left_only = yrdataset[yrdataset["exists"] == "left_only"]
print(left_only["BUYER_COUNTY"].unique())
