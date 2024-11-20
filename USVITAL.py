import pandas as pd
import zipfile
import requests
from io import BytesIO


pd.set_option("mode.copy_on_write", True)

# Updated Dropbox URL
zip_file_url = "https://www.dropbox.com/scl/fi/bnkoej224ve1tr35fhek8/US_VitalStatistics.zip?rlkey=oenpdsvsiovlqw7v7j1yhldye&e=1&st=3qbr6ddn&dl=1"

# Download the zip file from the URL
response = requests.get(zip_file_url)
response.raise_for_status()  # Ensure the request was successful

# Open the zip file from the downloaded content
with zipfile.ZipFile(BytesIO(response.content)) as zip_ref:
    # Initialize a list to store filtered data frames
    data_frames = []

    # Iterate through each file in the ZIP archive
    for file_name in zip_ref.namelist():
        if file_name.endswith(".txt"):  # Only process .txt files
            with zip_ref.open(file_name) as txt_file:
                try:
                    # Attempt to read the file with a different encoding
                    df = pd.read_csv(
                        txt_file, delimiter="\t", encoding="latin1"
                    )  # Try 'latin1' or 'iso-8859-1'

                    # Filter for the years 2007 to 2015
                    if "Year" in df.columns:
                        df_filtered = df[(df["Year"] >= 2007) & (df["Year"] <= 2015)]
                        data_frames.append(df_filtered)

                except UnicodeDecodeError:
                    print(f"Encoding error in file: {file_name}")
                    # Handle the error, or try another encoding if necessary

# Combine all filtered data into a single DataFrame
US_VitalStatistics2007_2015 = pd.concat(data_frames, ignore_index=True)

# Display the filtered data
US_VitalStatistics2007_2015.sample(30)
US_VitalStatistics2007_2015.columns
US_VitalStatistics2007_2015.shape

# Assuming 'county' is the name of the column in the DataFrame that contains "County, State"
US_VitalStatistics2007_2015[["County", "State"]] = US_VitalStatistics2007_2015[
    "County"
].str.split(",", expand=True)

# Trim any extra whitespace from the 'State' column
US_VitalStatistics2007_2015["State"] = US_VitalStatistics2007_2015["State"].str.strip()

# Display the updated DataFrame with the new 'State' column
US_VitalStatistics2007_2015.sample(10)
US_VitalStatistics2007_2015.shape

# Filter for rows where State is FL or DC and control Georgia, Alabama, Mississippi, South Carolina, North Carolina , Oregon, Colorado, Montana, Idaho, Pennsylvania
US_VitalStatistics2007_2015Filtered = US_VitalStatistics2007_2015[
    US_VitalStatistics2007_2015["State"].isin(
        ["FL", "WA", "AL", "MS", "SC", "NC", "OR", "CO", "MT", "ID", "PA", "GA"]
    )
]

# Display the filtered DataFrame
US_VitalStatistics2007_2015Filtered.sample(10)

columns_to_keep = [
    "County",
    "County Code",
    "State",
    "Year",
    "Year Code",
    "Drug/Alcohol Induced Cause",
    "Drug/Alcohol Induced Cause Code",
    "Deaths",
]
US_VitalStatistics2007_2015Filtered = US_VitalStatistics2007_2015Filtered[
    columns_to_keep
]

# US_VitalStatistics2007_2015Filtered.isnull().sum()
# US_VitalStatistics2007_2015Filtered.isna().sum()
US_VitalStatistics2007_2015Filtered = (
    US_VitalStatistics2007_2015Filtered.drop_duplicates()
)
US_VitalStatistics2007_2015Filtered.shape
US_VitalStatistics2007_2015Filtered.sample(20)

# Filter for only drug related causes of death ! See Notebook for how to
US_VitalStatistics2007_2015Filtered = US_VitalStatistics2007_2015Filtered[
    US_VitalStatistics2007_2015Filtered["Drug/Alcohol Induced Cause"].isin(
        [
            "All other drug-induced causes",
            "Drug poisonings (overdose) Undetermined (Y10-Y14)",
            "Drug poisonings (overdose) Suicide (X60-X64)",
            "Drug poisonings (overdose) Unintentional (X40-X44)",
        ]
    )
]

US_VitalStatistics2007_2015Filtered["Deaths"] = US_VitalStatistics2007_2015Filtered[
    "Deaths"
].astype(float)

US_VitalStatistics2007_2015Filtered.sample(30)


US_VitalStatistics2007_2015Filtered.to_csv(
    "US_VitalStatistics2007_2015Filtered.csv", index=False
)
