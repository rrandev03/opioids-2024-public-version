import pandas as pd
import numpy as np

pd.set_option("mode.copy_on_write", True)

def replace_missing(death_count, pop, avg_rate):
    if np.isnan(death_count):
        return pop * avg_rate
    else:
        return death_count

mortality = pd.read_csv("../../100_data/102_processed_data/US_VitalStatistics2007_2015Filtered.csv")
mortality.head()

#Filter for only overdose deaths
mortality_all = mortality.loc[mortality['Drug/Alcohol Induced Cause'] == 'Drug poisonings (overdose) Unintentional (X40-X44)', :]
mortality_all.head()

pop = pd.read_csv("../../100_data/102_processed_data/cdc_pop_data.csv")
pop.head()

# Clean the mortality data to deliminate the County column
mortality_all["County"] = mortality_all["County"].str.split("County").str[0]

# Clean the mortality data to make the County column all uppercase
mortality_all["County"] = mortality_all["County"].str.upper()

#Aggregate mortality data by county-year
mortality_all_grouped = (
    mortality_all.groupby(["County", "County Code", "State", "Year"])
    .agg({"Deaths": "sum"})
    .reset_index()
)

merged_mort_cdc = pd.merge(
    mortality_all_grouped,
    pop,
    how="outer",
    left_on=["County Code", "Year"],
    right_on=["County Code", "year"],
    indicator=True,
    validate="1:1",
)

#Check county-years with deaths but no populations
left_only = merged_mort_cdc[merged_mort_cdc["_merge"] == "left_only"]
print(f"The number of county-year observations with death data but no population data is: {len(left_only["County"])}.")

#Check county-years with populations but no no death data
right_only = merged_mort_cdc[merged_mort_cdc["_merge"] == "right_only"]
print(f"The number of county-year observations with population data but no death data is: {len(right_only["county_name"])}.")

#Check that population data is complete for each of the 12 states and that we can use it to infer what counties are missing death data
wa_count = 39
id_count = 44
pa_count = 67
mt_count = 56
or_count = 36
co_count = 64

al_count = 67
fl_count = 67
ga_count = 159
ms_count = 82
nc_count = 100
sc_count = 46

assert len(pop[pop["state_name"] == "AL"]) == al_count * 9
assert len(pop[pop["state_name"] == "FL"]) == fl_count * 9
assert len(pop[pop["state_name"] == "GA"]) == ga_count * 9
assert len(pop[pop["state_name"] == "MS"]) == ms_count * 9
assert len(pop[pop["state_name"] == "NC"]) == nc_count * 9
assert len(pop[pop["state_name"] == "SC"]) == sc_count * 9
assert len(pop[pop["state_name"] == "WA"]) == wa_count * 9
assert len(pop[pop["state_name"] == "ID"]) == id_count * 9
assert len(pop[pop["state_name"] == "PA"]) == pa_count * 9
assert len(pop[pop["state_name"] == "MT"]) == mt_count * 9
assert len(pop[pop["state_name"] == "OR"]) == or_count * 9
assert len(pop[pop["state_name"] == "CO"]) == co_count * 9

#Get death rate for each county-year
merged_mort_cdc["Death Rate"] = (
    merged_mort_cdc["Deaths"] / merged_mort_cdc["Population"]
)

#Add average death rate by each state-year for each observation
merged_mort_cdc["avg_rate_state"] = merged_mort_cdc.groupby(by=["state_name", "year"])[
    "Death Rate"
].transform("mean")

#Add imputed deaths for county-years missing death counts based on the average death rate for its state-year
merged_mort_cdc["Modified_Deaths"] = merged_mort_cdc.apply(
    lambda row: replace_missing(
        row["Deaths"], row["Population"], row["avg_rate_state"]
    ),
    axis=1,
)

#Change any imputed values that are 10 or above to be 9
merged_mort_cdc.loc[
    (merged_mort_cdc["Modified_Deaths"] >= 10) & (np.isnan(merged_mort_cdc["Deaths"])),
    "Modified_Deaths",
] = 9

#Make sure that the above step worked properly
assert (
    sum(
        (
            (merged_mort_cdc["Modified_Deaths"] >= 10)
            & (np.isnan(merged_mort_cdc["Deaths"]))
        )
    )
    == 0
)

#Drop MT-2011 observations (should be 56 counties)
merged_mort_cdc = merged_mort_cdc.loc[
    ~(
        (merged_mort_cdc["state_name"] == "MT")
        & (merged_mort_cdc["year"] == 2011)
    ),
    :,
]

#Prepare final dataset
merged_mort_cdc_final = merged_mort_cdc[
    [
        "year",
        "County Code",
        "county_name",
        "state_name",
        "Modified_Deaths",
        "Population",
        "avg_rate_state",
    ]
]

merged_mort_cdc_final["Modified_Deaths"] = round(
    merged_mort_cdc_final["Modified_Deaths"]
)

merged_mort_cdc_final = merged_mort_cdc_final.rename(
    columns={
        "year": "Year",
        "county_name": "County Name",
        "state_name": "State Name",
        "Modified_Deaths": "Unintentional Overdose Deaths",
        "avg_rate_state": "Average Death Rate for State-Year",
    }
)

#Check to make sure there are no missing values in any columns and that the length of the final dataset is as expected 
assert not merged_mort_cdc_final.isna().any().any()
assert len(merged_mort_cdc_final) == 7387

#Save to csv
merged_mort_cdc_final.to_csv("../../100_data/102_processed_data/cdc_flwa_mort_data.csv")

#Alternative method where counties with a population below 40000 are dropped
merged_mort_cdc_drop = pd.merge(
    mortality_all_grouped,
    pop,
    how="outer",
    left_on=["County Code", "Year"],
    right_on=["County Code", "year"],
    indicator=True,
    validate="1:1",
)

#Drop counties below 40000
merged_mort_cdc_drop = merged_mort_cdc_drop.loc[merged_mort_cdc_drop["Population"] > 40000, :]
assert sum(merged_mort_cdc_drop["Population"] <= 40000) == 0

#Calculate death rate column
merged_mort_cdc_drop["Death Rate"] = (
    merged_mort_cdc_drop["Deaths"] / merged_mort_cdc_drop["Population"]
)

#Get average death rate for each state-year 
merged_mort_cdc_drop["Avg Death Rate For State-Year"] = merged_mort_cdc_drop.groupby(
    by=["state_name", "year"]
)["Death Rate"].transform("mean")

#Add imputed deaths column based on average death rate & population
merged_mort_cdc_drop["Modified_Deaths"] = merged_mort_cdc_drop.apply(
    lambda row: replace_missing(
        row["Deaths"], row["Population"], row["Avg Death Rate For State-Year"]
    ),
    axis=1,
)

#Change any imputed death counts that are above 9 to be 9
merged_mort_cdc_drop.loc[
    (merged_mort_cdc_drop["Modified_Deaths"] >= 10)
    & (np.isnan(merged_mort_cdc_drop["Deaths"])),
    "Modified_Deaths",] = 9

assert (
    sum(
        (
            (merged_mort_cdc_drop["Modified_Deaths"] >= 10)
            & (np.isnan(merged_mort_cdc_drop["Deaths"]))
        )
    )
    == 0
)

#Drop MT-2011 observations (should be 7 counties)
merged_mort_cdc_drop = merged_mort_cdc_drop.loc[
    ~(
        (merged_mort_cdc_drop["state_name"] == "MT")
        & (merged_mort_cdc_drop["year"] == 2011)
    ),
    :,
]

#Check length of dataset
assert len(merged_mort_cdc_drop) == 3223

#Prepare final dataset
merged_mort_cdc_drop_final = merged_mort_cdc_drop[
    [
        "year",
        "County Code",
        "county_name",
        "state_name",
        "Modified_Deaths",
        "Population",
        "Avg Death Rate For State-Year",
    ]
]

merged_mort_cdc_drop_final["Modified_Deaths"] = round(
    merged_mort_cdc_drop_final["Modified_Deaths"]
)

#Check to make sure all values are filled in
assert not merged_mort_cdc_drop_final.isna().any().any()

merged_mort_cdc_drop_final = merged_mort_cdc_drop_final.rename(
    columns={
        "year": "Year",
        "county_name": "County Name",
        "state_name": "State Name",
        "Modified_Deaths": "Unintentional Overdose Deaths",
    }
)
merged_mort_cdc_drop_final = merged_mort_cdc_drop_final.reset_index(drop=True)

#Save to csv
merged_mort_cdc_drop_final.to_csv("../../100_data/102_processed_data/cdc_flwa_mort_data_below40k.csv")