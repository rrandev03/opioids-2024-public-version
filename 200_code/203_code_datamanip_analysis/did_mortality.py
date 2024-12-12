""" Difference in Difference Analysis on Mortality Rate """

## Import Data and preliminary treatment

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm


df_mort = pd.read_csv(
    "../../100_data/102_processed_data/cdc_flwa_mort_data_below40k.csv"
)

# Creat a new column
df_mort["mort_per_1_000_000_cap"] = (
    df_mort["Unintentional Overdose Deaths"] / df_mort["Population"] * 1_000_000
)


## If read from another dataset
# df_mort = pd.read_csv(
#     "../../100_data/102_processed_data/cdc_flwa_mort_data.csv"
# )
# df_mort["mort_per_1_000_000_cap"] = (
#     df_mort["Drug-Related Deaths"] / df_mort["Population"] * 1_000_000
# )


# Aggregate the data by state and year
df_agg = df_mort.groupby(["State Name", "Year"], as_index=False)[
    ["mort_per_1_000_000_cap"]
].mean()


## FL Diff-in-diff Graph
# Define Florida and control states
controls_FL = ["GA", "AL", "MS", "SC", "NC"]

# Filter the DataFrame for Florida and control states
df_agg_FL = df_agg[df_agg["State Name"].isin(["FL"] + controls_FL)].copy()

# Add Group column (Florida vs Control States)
df_agg_FL["Group"] = np.where(
    df_agg_FL["State Name"] == "FL", "Florida", "Control States"
)

# Add Period column (Pre-2010 vs Post-2010)
df_agg_FL["Period"] = np.where(df_agg_FL["Year"] < 2010, "Pre-2010", "Post-2010")


## WA Diff-in-diff Graph
# Define WA and control states
controls_WA = ["OR", "CO", "MT", "ID", "PA"]

# Filter the DataFrame for Washington and control states
df_agg_WA = df_agg[df_agg["State Name"].isin(["WA"] + controls_WA)].copy()

# Add Group column (Washington vs Control States)
df_agg_WA["Group"] = np.where(
    df_agg_WA["State Name"] == "WA", "Washington", "Control States"
)

# Add Period column (Pre-2012 vs Post-2012)
df_agg_WA["Period"] = np.where(df_agg_WA["Year"] < 2012, "Pre-2012", "Post-2012")

# Add Years From Policy Change for Florida
df_agg_FL["Years From Policy Change"] = df_agg_FL["Year"] - 2010

# Add Years From Policy Change for Washington
df_agg_WA["Years From Policy Change"] = df_agg_WA["Year"] - 2012


## Function to plot regression with CI
def plot_regression_with_CI(
    data, treatment_year, yvar, groupvar, title, xlabel, ylabel, fig_name, caption, xlim
):
    """
    Plots a Difference-in-Differences graph with consistent line styles (solid for both groups)
    and simplified legend without pre/post distinction.

    Parameters:
    - data: DataFrame containing the data
    - treatment_year: The year the policy was implemented
    - yvar: The dependent variable to plot
    - groupvar: The grouping variable for treatment/control groups
    - title: Title of the plot
    - xlabel: X-axis label
    - ylabel: Y-axis label
    - fig_name: name of png file to save the plot to
    """
    plt.figure(figsize=(12, 8))
    colors = {"Florida": "blue", "Washington": "blue", "Control States": "orange"}

    for group in data[groupvar].unique():
        subset = data[data[groupvar] == group]

        # Pre-treatment regression
        pre_treatment = subset[subset["Years From Policy Change"] < 0]
        pre_treatment = pre_treatment.sort_values(by='Years From Policy Change')
        pre_model = sm.OLS(
            pre_treatment[yvar], sm.add_constant(pre_treatment["Years From Policy Change"])
        ).fit()
        pre_years = pre_treatment["Years From Policy Change"]
        pre_pred = pre_model.get_prediction(sm.add_constant(pre_years)).summary_frame()
        plt.plot(
            pre_years,
            pre_pred["mean"],
            label=(
                group if group not in plt.gca().get_legend_handles_labels()[1] else None
            ),
            color=colors[group],
            linestyle="solid",
            linewidth=2,
        )
        plt.fill_between(
            pre_years,
            pre_pred["mean_ci_lower"],
            pre_pred["mean_ci_upper"],
            color=colors[group],
            alpha=0.2,
        )

        # Post-treatment regression
        post_treatment = subset[subset["Years From Policy Change"] >= 0]
        post_treatment = post_treatment.sort_values(by='Years From Policy Change')
        post_model = sm.OLS(
            post_treatment[yvar], sm.add_constant(post_treatment["Years From Policy Change"])
        ).fit()
        post_years = post_treatment["Years From Policy Change"]
        post_pred = post_model.get_prediction(
            sm.add_constant(post_years)
        ).summary_frame()
        plt.plot(
            post_years,
            post_pred["mean"],
            color=colors[group],
            linestyle="solid",
            linewidth=2,
        )
        plt.fill_between(
            post_years,
            post_pred["mean_ci_lower"],
            post_pred["mean_ci_upper"],
            color=colors[group],
            alpha=0.2,
        )

    # Add a vertical line for the treatment year
    plt.axvline(x=treatment_year, color="black", linestyle="--", label="Policy Year")

    # Customize the plot
    plt.title(title, fontsize=16)
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    # Set x-axis limits explicitly
    plt.xlim(xlim)
    plt.legend(title="Group", fontsize=10)
    plt.grid(alpha=0.4)
    plt.tight_layout()
    # Add caption below the graph
    plt.figtext(
        0,
        -0.1,
        caption,
        wrap=True,
        horizontalalignment="left",
        fontsize=10,
    )
    plt.savefig(f"../../300_reports/302_figures/{fig_name}.png", bbox_inches='tight')
    plt.show()


# Call the plotting function to plot FL
plot_regression_with_CI(
    data=df_agg_FL,
    treatment_year=0,
    yvar="mort_per_1_000_000_cap",
    groupvar="Group",
    title="Difference-in-Differences Analysis of Mortality Rate: Florida vs Control States",
    xlabel="Years From Policy Change",
    ylabel="Unintentional Overdose Deaths per 1 Million",
    fig_name="did_mort_fl",
    caption="FIGURE C: This graph compares trends in unintentional overdose deaths per 1 million people in Florida and its control states (Georgia, Alabama, Mississippi, North Carolina, and South Carolina) before and after the 2010 opioid policy implementation. The blue line represents Florida, which shows a significant decline in mortality rates post-policy. The orange line represents the control states, which demonstrate a steady or increasing trend in mortality rates. The vertical dashed line marks the policy implementation year, and shaded regions represent 95% confidence intervals.",
    xlim = (-3,5)
)

# Call the plotting function to plot WA
plot_regression_with_CI(
    data=df_agg_WA,
    treatment_year=0,
    yvar="mort_per_1_000_000_cap",
    groupvar="Group",
    title="Difference-in-Differences Analysis of Mortality Rate: Washington vs Control States",
    xlabel="Years From Policy Change",
    ylabel="Unintentional Overdose Deaths per 1 Million",
    fig_name="did_mort_wa",
    caption="FIGURE G: This graph compares trends in unintentional overdose deaths per 1 million people in Washington and its control states (Oregon, Colorado, Montana, Idaho, and Pennsylvania) before and after the 2012 opioid policy implementation. The blue line represents Washington, which shows a modest increase in mortality rates post-policy, while the orange line representing control states shows a sharper increase. The vertical dashed line marks the policy implementation year, and shaded regions represent 95% confidence intervals.",
    xlim = (-5,3)
)
