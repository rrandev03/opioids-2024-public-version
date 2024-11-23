import pandas as pd

# List of years to iterate over
years = range(2007, 2016)

# Base file path with a placeholder for the year
base_path = "../../100_data/101_raw_data/population/pop_{year}.txt"

# List to hold DataFrames
dataframes = []

# Loop over each year, dynamically create the file path, and process the data
for year in years:
    file_path = base_path.format(year=year)  # Create the file path dynamically
    df = pd.read_csv(file_path, sep="\t")  # Read the file
    df["year"] = year  # Add the year column
    df = df.drop(columns=["Notes"])  # Drop the Notes column
    df = df.dropna()  # Remove rows with NaN values
    dataframes.append(df)  # Add the processed DataFrame to the list

# Concatenate all DataFrames into a single DataFrame
all_pop_data = pd.concat(dataframes, ignore_index=True)

# Deliminate the County column
all_pop_data["county_name"] = all_pop_data["County"].str.split(", ").str[0]
all_pop_data["state_name"] = all_pop_data["County"].str.split(", ").str[1]
all_pop_data = all_pop_data.drop(columns=["County"])

# Seperating the county name from the word "County"
all_pop_data["county_name"] = all_pop_data["county_name"].str.split(" County").str[0]

# Clean data to make the County column all uppercase
all_pop_data["county_name"] = all_pop_data["county_name"].str.upper()

# create a variable, total_state_pop that is a group_by year, state, county, aggregate sum of population

# Check the result
print(all_pop_data.head())

# Save to a CSV file
all_pop_data.to_csv("../../100_data/102_processed_data/cdc_pop_data.csv", index=False)
