import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
import seaborn as sns

# Load the data
mortality = pd.read_csv('../../100_data/102_processed_data/cdc_flwa_mort_data_below40k.csv')

# Subset mortality data by FL & WA
fl_mortality = mortality.loc[mortality["State Name"] == "FL", :]
wa_mortality = mortality.loc[mortality["State Name"] == "WA", :]

# Add pre vs. post policy period column to FL
fl_mortality["Period"] = (mortality["Year"] >= 2010).astype(int)
fl_mortality["Period"] = fl_mortality["Period"].map({0: "Pre Policy", 1: "Post Policy"})
fl_mortality.head()

# Get overdose per 1 million people column
fl_mortality["Unintentional Overdose Deaths per 1 Million"] = (
    fl_mortality["Unintentional Overdose Deaths"] / fl_mortality["Population"] * 1000000
)

fl_mortality.head()

# Plot FL pre-post
sns.set_style(
    "whitegrid",
    {
        "axes.edgecolor": "black",
        "axes.spines.right": True,
        "axes.spines.top": True,
        "axes.spines.bottom": True,
        "axes.spines.left": True,
    },
)

# Years from change
fl_mortality["Years From Policy Change"] = fl_mortality["Year"] - 2010

res = sns.lmplot(
    data=fl_mortality,
    x="Years From Policy Change",
    y="Unintentional Overdose Deaths per 1 Million",
    hue="Period",
    scatter=False,
    palette="bright",
    height=6,
    aspect=1.5,
    legend=False,
)

# Add vertical dotted line for policy year
plt.axvline(
    x=0, color="black", linestyle="dotted", linewidth=1.5, label="Policy Year"
)

# Set x-axis limits explicitly
plt.xlim(-3, 5)

# Move legend inside the plot
plt.legend(
    title="Policy Period",
    loc="upper left",
    bbox_to_anchor=(0.7, 0.8),
    fontsize=10,
    title_fontsize=11,
)

# Add full spines for closed box
ax = plt.gca()
for spine in ax.spines.values():
    spine.set_visible(True)  # Make all spines visible

plt.tick_params(axis="both", which="both", direction="in", length=0)
plt.title("Unintentional Overdose Deaths per 1 Million People in Florida", fontsize=14, pad=15)
plt.xlabel("Years From Policy Change", fontsize=12)
plt.ylabel("Unintentional Overdose Deaths per 1 Million", fontsize=12)
plt.grid(alpha=0.4)
plt.tight_layout()
# Add a caption below the graph
plt.figtext(
    0,
    -0.1,
    "FIGURE A: This graph shows the trends in unintentional overdose deaths in Florida per 1 million people relative to the 2010 opioid regulation policy implementation. The pre-policy period (blue line) shows a slight increase in overdose deaths, while the post-policy period (orange line) demonstrates a steady decline. The vertical dotted line represents the year of policy implementation. Shaded regions depict 95% confidence intervals.",
    fontsize=10,
    ha="left",
    wrap=True,
)
plt.savefig('../../300_reports/302_figures/pp_mort_fl.png', bbox_inches='tight')
plt.show()

# Add pre vs. post policy period column to WA
wa_mortality["Period"] = (wa_mortality["Year"] >= 2012).astype(int)
wa_mortality["Period"] = wa_mortality["Period"].map({0: "Pre Policy", 1: "Post Policy"})

# Get overdose per capita column for WA
wa_mortality["Unintentional Overdose Deaths per 1 Million"] = (
    wa_mortality["Unintentional Overdose Deaths"] / wa_mortality["Population"] * 1000000
)

# Years from change
wa_mortality["Years From Policy Change"] = wa_mortality["Year"] - 2012

# Plot WA pre-post
res = sns.lmplot(
    data=wa_mortality,
    x="Years From Policy Change",
    y="Unintentional Overdose Deaths per 1 Million",
    hue="Period",
    scatter=False,
    palette="bright",
    height=6,
    aspect=1.5,
    legend=False,
)

# Add vertical dotted line for policy year
plt.axvline(
    x=0, color="black", linestyle="dotted", linewidth=1.5, label="Policy Year"
)

# Set x-axis limits explicitly
plt.xlim(-5, 3)

# Move legend inside the plot
plt.legend(
    title="Policy Period",
    loc="upper left",
    bbox_to_anchor=(0.7, 0.8),
    fontsize=10,
    title_fontsize=11,
)

# Add full spines for closed box
ax = plt.gca()
for spine in ax.spines.values():
    spine.set_visible(True)  # Make all spines visible

plt.tick_params(axis="both", which="both", direction="in", length=0)
plt.title("Unintentional Overdose Deaths per 1 Million People in Washington", fontsize=14, pad=15)
plt.xlabel("Years From Policy Change", fontsize=12)
plt.ylabel("Unintentional Overdose Deaths per 1 Million", fontsize=12)
plt.grid(alpha=0.4)
plt.tight_layout()
# Add a caption below the graph
plt.figtext(
    0,
    -0.1,
    "FIGURE E: This graph shows the trends in unintentional overdose deaths in Washington per 1 million people relative to the 2012 prescribing guidelines. The pre-policy period (blue line) shows a gradual decline in overdose deaths, while the post-policy period (orange line) shows a slight increase. The vertical dotted line represents the year of policy implementation. Shaded regions depict 95% confidence intervals.",
    fontsize=10,
    ha="left",
    wrap=True,
)
plt.savefig('../../300_reports/302_figures/pp_mort_wa.png', bbox_inches='tight')
plt.show()
