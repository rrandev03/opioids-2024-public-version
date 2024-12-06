import pandas as pd
import numpy as np

pd.set_option("mode.copy_on_write", True)

# Change back after tests
zip_file = "~/Downloads/arcos_all.zip"

FL_related_states = [
    "FL",
    "GA",
    "AL",
    "MS",
    "SC",
    "NC",
]
WA_related_states = [
    "WA",
    "OR",
    "CO",
    "MT",
    "ID",
    "PA",
]

relevant_drugs = [
    "CODEINE",
    "OXYCODONE",
    "HYDROCODONE",
    "MORPHINE",
    "OXYMORPHONE",
    "MEPERIDINE",
    "HYDROMORPHONE",
    "TAPENTADOL",
]

chunk_size = 1_000_000

processed_data = []

for chunk in pd.read_csv(zip_file, delimiter="\t", chunksize=chunk_size):
    # Only keep variables that we are interested in
    chunk = chunk[
        [
            # "BUYER_DEA_NO",
            "BUYER_NAME",
            "BUYER_BUS_ACT",
            # "BUYER_ADDRESS1",
            # "BUYER_CITY",
            "BUYER_STATE",
            # "BUYER_ZIP",
            "BUYER_COUNTY",
            "TRANSACTION_DATE",
            # "NDC_NO",
            "Measure",
            "DRUG_NAME",
            "DOSAGE_UNIT",
            "CALC_BASE_WT_IN_GM",
            "Dosage_Strength",
            "MME_Conversion_Factor",
            "MME",
        ]
    ]

    # Filter to keep FL, WA, and control states here:
    chunk_filtered = chunk[
        chunk["BUYER_STATE"].isin(FL_related_states + WA_related_states)
    ]
    # Filter to keep relevant drug shipments only:
    chunk_filtered = chunk_filtered[chunk_filtered["DRUG_NAME"].isin(relevant_drugs)]

    # Filter to keep relevant drug forms only:
    # chunk_filtered = chunk_filtered[chunk_filtered["Measure"] != "RAWPW"]

    # Filter to keep non-DEA buyers only:
    # chunk_filtered = chunk_filtered[chunk_filtered["BUYER_NAME"] != "DRUG ENFORCEMENT ADMIN"]

    # Create year and month columns
    chunk_filtered["TRANSACTION_DATE"] = pd.to_datetime(
        chunk_filtered["TRANSACTION_DATE"]
    )
    chunk_filtered["Year"] = chunk_filtered["TRANSACTION_DATE"].dt.year
    chunk_filtered["Month"] = chunk_filtered["TRANSACTION_DATE"].dt.month

    # Create strength column
    chunk_filtered["base_weight_strength"] = (
        chunk_filtered["CALC_BASE_WT_IN_GM"] * chunk_filtered["MME_Conversion_Factor"]
    )

    processed_data.append(chunk_filtered)

df_prescription = pd.concat(processed_data)
df_prescription.head()

df_prescription_2007_2015 = df_prescription.loc[
    (df_prescription["Year"] >= 2007) & (df_prescription["Year"] <= 2015)
]

filter = ["MANUFACTURER", "ANALYTICAL LAB", "DISTRIBUTOR", "REVERSE DISTRIB"]

df_prescription_2007_2015 = df_prescription_2007_2015[
    ~df_prescription_2007_2015["BUYER_BUS_ACT"].isin(filter)
]

df_prescription_2007_2015 = df_prescription_2007_2015[
    df_prescription_2007_2015["Measure"] != "RAWPW"
]

#Drop NAs (very few) in calc_base_weight_gm column
df_prescription_2007_2015 = df_prescription_2007_2015.dropna(
    subset=["CALC_BASE_WT_IN_GM"]
)

# Aggregate the data
df_aggregated = (
    df_prescription_2007_2015.groupby(["BUYER_STATE", "BUYER_COUNTY", "Year"])
    .agg(
        {
            "DOSAGE_UNIT": "sum",
            "Dosage_Strength": "sum",
            "CALC_BASE_WT_IN_GM": "sum",
            "base_weight_strength": "sum",
            "MME": "sum",
        }
    )
    .reset_index()
)

#Change state column to categorical dtype
df_aggregated["BUYER_STATE"] = df_aggregated["BUYER_STATE"].astype("category")

df_aggregated.to_csv(
    "../../100_data/102_processed_data/w_filters_fl_wa_agg_2007_2015.csv", index=False
)