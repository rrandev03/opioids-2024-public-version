import pandas as pd
import numpy as np
import seaborn as sns 
import matplotlib.pyplot as plt
import statsmodels.api as sm

pd.set_option("mode.copy_on_write", True)

prescriptions = pd.read_csv('../../100_data/102_processed_data/w_filters_cdc_flwa_pop_data.csv')

prescriptions.head()

prescriptions['opioid_mg_per_cap'] = prescriptions['base_weight_strength'] / prescriptions['population'] * 1000

## FL Diff-in-diff Graph
# Define Florida and control states
controls_FL = ["GA", "AL", "MS", "SC", "NC"]

# Filter for Florida and control states
df_FL = prescriptions[prescriptions["state_name"].isin(["FL"] + controls_FL)]

# Add Group column (Florida vs Control States)
df_FL["Group"] = np.where(
    df_FL["state_name"] == "FL", "Florida", "Control States"
)

# Add Period column (Pre-2010 = 0 & Post-2010 = 1)
df_FL["Period"] = np.where(df_FL["year"] < 2010, 0, 1)

#Add years from policy change column
df_FL["Years_From_Change"] = df_FL['year'] - 2010

controls_WA = ["OR", "CO", "MT", "ID", "PA"]

# Filter for Washington and control states
df_WA = prescriptions[prescriptions["state_name"].isin(["WA"] + controls_WA)]

# Add Group column (WA vs Control States)
df_WA["Group"] = np.where(
    df_WA["state_name"] == "WA", "Washington", "Control States"
)

# Add Period column (Pre-2012 = 0 & Post-2012 = 1)
df_WA["Period"] = np.where(df_WA["year"] < 2012, 0, 1)

#Add years from policy change column
df_WA["Years_From_Change"] = df_WA['year'] - 2012

## Function to plot regression with CI
def plot_regression_with_CI(
    data, treatment_year, yvar, groupvar, title, xlabel, ylabel, fig_name, caption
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
        pre_treatment = subset[subset['Years_From_Change'] < 0]
        pre_treatment = pre_treatment.sort_values(by='Years_From_Change')
        pre_model = sm.OLS(
            pre_treatment[yvar], sm.add_constant(pre_treatment["Years_From_Change"])
        ).fit()
        pre_years = pre_treatment["Years_From_Change"]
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
        post_treatment = subset[subset["Years_From_Change"] >= 0]
        post_treatment = post_treatment.sort_values(by=['Years_From_Change'])
        post_model = sm.OLS(
            post_treatment[yvar], sm.add_constant(post_treatment["Years_From_Change"])
        ).fit()
        post_years = post_treatment["Years_From_Change"]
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
        

    plt.axvline(x=treatment_year, color="black", linestyle="--", label="Policy Year")

    plt.title(title, fontsize=16)
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    plt.legend(title="Group", fontsize=10)
    plt.grid(alpha=0.4)
    plt.tight_layout()
    
    plt.figtext(
        0,
        -0.1,
        caption,
        wrap=True,
        horizontalalignment="left",
        fontsize=10,
    )
    plt.savefig(f'../../300_reports/302_figures/{fig_name}.png', bbox_inches='tight')
    plt.show()


# Call the plotting function to plot FL
plot_regression_with_CI(
    data=df_FL,
    treatment_year=0,
    yvar="opioid_mg_per_cap",
    groupvar="Group",
    title="Difference-in-Differences Analysis of Opioid Volume: Florida vs Control States",
    xlabel="Years From Policy Change",
    ylabel="Morphine Equivalents per Capita (mg)",
    fig_name='did_prescriptions_fl',
    caption="FIGURE D: This graph compares trends in opioid shipments (measured in morphine milligram equivalents per capita) in Florida and its control states (Georgia, Alabama, Mississippi, North Carolina, and South Carolina) relative to the 2010 policy implementation. Florida (blue line) experienced a sharp decline in opioid shipments post-policy, while control states (orange line) showed only a slight decline. The vertical dashed line represents the year of policy implementation, and shaded regions represent 95% confidence intervals."
)

# Call the plotting function to plot WA
plot_regression_with_CI(
    data=df_WA,
    treatment_year=0,
    yvar="opioid_mg_per_cap",
    groupvar="Group",
    title="Difference-in-Differences Analysis of Opioid Volume: Washington vs Control States",
    xlabel="Years From Policy Change",
    ylabel="Morphine Equivalents per Capita (mg)",
    fig_name='did_prescriptions_wa',
    caption="FIGURE H: This graph compares trends in opioid shipments (measured in morphine milligram equivalents per capita) in Washington and its control states (Oregon, Colorado, Idaho, Montana, and Pennsylvania) relative to the 2012 policy implementation. Washington (blue line) experienced a steeper post-policy decline compared to its control states (orange line), suggesting a potential impact of the policy. The vertical dashed line represents the year of policy implementation, and shaded regions represent 95% confidence intervals."
)
