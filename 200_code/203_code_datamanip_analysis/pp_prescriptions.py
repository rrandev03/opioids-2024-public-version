import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

pd.set_option("mode.copy_on_write", True)


prescriptions = pd.read_csv(
    "../../100_data/102_processed_data/w_filters_cdc_flwa_pop_data.csv"
)

# Subset mortality data by FL & WA
fl_prescriptions = prescriptions.loc[prescriptions["state_name"] == "FL", :]
wa_prescriptions = prescriptions.loc[prescriptions["state_name"] == "WA", :]

# Add pre vs. post policy period column to FL
fl_prescriptions["Period"] = (fl_prescriptions["year"] >= 2010).astype(int)
fl_prescriptions["Period"] = fl_prescriptions["Period"].map(
    {0: "Pre Policy", 1: "Post Policy"}
)
fl_prescriptions.head()

# Years from change
fl_prescriptions["Years From Policy Change"] = fl_prescriptions["year"] - 2010

# Get shipments per capita column
fl_prescriptions["Opioid Volume (mg) per Capita"] = (
    fl_prescriptions["base_weight_strength"] / fl_prescriptions["population"] * 1000
)
fl_prescriptions.head()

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

# Define explicit color mapping
palette = {"Pre Policy": "blue", "Post Policy": "orange"}

# Plot FL pre-post
res = sns.lmplot(
    data=fl_prescriptions,
    x="Years From Policy Change",
    y="Opioid Volume (mg) per Capita",
    hue="Period",
    scatter=False,
    palette=palette,
    height=6,
    aspect=1.5,
    legend=False,
)

# Add vertical dotted line for policy year
plt.axvline(x=0, color="black", linestyle="dotted", linewidth=1.5, label="Policy Year")

# Move legend inside the plot
plt.legend(
    title="Policy Period",
    loc="upper left",
    bbox_to_anchor=(0.8, 0.8),
    fontsize=10,
    title_fontsize=11,
)

# Add full spines for closed box
ax = plt.gca()
for spine in ax.spines.values():
    spine.set_visible(True)  # Make all spines visible

plt.tick_params(axis="both", which="both", direction="in", length=0)
plt.title("Opioid Volume per Capita in Florida", fontsize=14, pad=15)
plt.xlabel("Years From Policy Change", fontsize=12)
plt.ylabel("Morphine Equivalents per Capita (mg)", fontsize=12)
plt.grid(alpha=0.4)
plt.tight_layout()
# Add a caption below the graph
plt.figtext(
    0,
    -0.1,
    "Note: This graph illustrates trends in opioid shipments in Florida, measured in morphine milligram equivalents per capita, relative to the 2010 policy implementation. The pre-policy period (blue line) shows a steady increase in opioid volume, while the post-policy period (orange line) demonstrates a significant decline. The vertical dotted line represents the year of policy implementation. Shaded regions depict 95% confidence intervals. Florida's control states for this analysis include Georgia, Alabama, Mississippi, North Carolina, and South Carolina.",
    fontsize=10,
    ha="left",
    wrap=True,
)
plt.savefig("../../300_reports/302_figures/pp_prescriptions_fl.png", bbox_inches='tight')
plt.show()


# Add pre vs. post policy period column to WA
wa_prescriptions["Period"] = (wa_prescriptions["year"] >= 2012).astype(int)
wa_prescriptions["Period"] = wa_prescriptions["Period"].map(
    {0: "Pre Policy", 1: "Post Policy"}
)
wa_prescriptions.head()

# Years from change
wa_prescriptions["Years From Policy Change"] = wa_prescriptions["year"] - 2012

# Add overdose per capita column
wa_prescriptions["Opioid Volume (mg) per Capita"] = (
    wa_prescriptions["base_weight_strength"] / wa_prescriptions["population"] * 1000
)
wa_prescriptions.head()

# Plot WA pre-post
sns.lmplot(
    data=wa_prescriptions,
    x="Years From Policy Change",
    y="Opioid Volume (mg) per Capita",
    hue="Period",
    scatter=False,
    palette="bright",
    height=6,
    aspect=1.5,
    legend=False,
)

# Add vertical dotted line for policy year
plt.axvline(x=0, color="black", linestyle="dotted", linewidth=1.5, label="Policy Year")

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
plt.title("Opioid Volume per Capita in Washington", fontsize=14, pad=15)
plt.xlabel("Years From Policy Change", fontsize=12)
plt.ylabel("Morphine Equivalents per Capita (mg)", fontsize=12)
plt.grid(alpha=0.4)
plt.tight_layout()
# Add a caption below the graph
plt.figtext(
    0,
    -0.1,
    "Note: This graph illustrates trends in opioid shipments in Washington, measured in morphine milligram equivalents per capita, relative to the 2012 policy implementation. The pre-policy period (blue line) shows a gradual increase in opioid volume, while the post-policy period (orange line) indicates a decline. The vertical dotted line represents the year of policy implementation. Shaded regions depict 95% confidence intervals. Washington's control states for this analysis include Oregon, Colorado, Idaho, Montana, and Pennsylvania.",
    fontsize=10,
    ha="left",
    wrap=True,
)
plt.savefig("../../300_reports/302_figures/pp_prescriptions_wa.png", bbox_inches='tight')
plt.show()
