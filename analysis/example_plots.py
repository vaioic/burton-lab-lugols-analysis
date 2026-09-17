import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import cm

df = pd.read_csv("../processed/20260916/overall_results.csv")

# Select just the Germline RNAi 3rd repeat\ctrl RNAi dataset
ctrl_RNAi = (df["dataset"] == r"Germline RNAi 3rd repeat\ctrl RNAi") & (
    df["exp_label"] == "ctrl RNAi"
)

ctrl_RNAi_300 = (df["dataset"] == r"Germline RNAi 3rd repeat\ctrl RNAi 300") & (
    df["exp_label"] == "ctrl RNAi 300"
)

# Get the angles and convert to radians
ctrl_RNAi_angle = np.radians(df[ctrl_RNAi]["mean_hue_angle_degrees"])
ctrl_RNAi_300_angle = np.radians(df[ctrl_RNAi_300]["mean_hue_angle_degrees"])

num_bins = 30  # Adjust this to change how wide the wedges are
bins = np.linspace(0, 2 * np.pi, num_bins + 1)

ctrl_RNAi_counts, _ = np.histogram(ctrl_RNAi_angle, bins=bins)
ctrl_RNAi_300_counts, _ = np.histogram(ctrl_RNAi_300_angle, bins=bins)

# 5. Compute the physical properties of the wedges
widths = np.diff(bins)
centers = bins[:-1] + widths / 2

# 6. Initialize and style the polar plot
fig, ax = plt.subplots(subplot_kw={"projection": "polar"})
ax.set_theta_zero_location("N")
ax.set_theta_direction(-1)

bar_colors = cm.hsv(centers / (2 * np.pi))


ax.bar(
    centers,
    ctrl_RNAi_counts,
    width=widths,
    bottom=0.0,
    color="red",
    edgecolor="darkslateGrey",
    alpha=0.5,
    label="ctrl_RNAi",
)

ax.bar(
    centers,
    ctrl_RNAi_300_counts,
    width=widths,
    bottom=0.0,
    color="yellow",
    edgecolor="darkslateGrey",
    alpha=0.5,
    label="ctrl_RNAi_300",
)

ax.legend(
    loc="upper left",
    bbox_to_anchor=(1.1, 1.0),  # (X, Y) coordinates relative to the plot
    title="Experimental Groups",  # Optional header for your legend box
    frameon=True,  # Keeps a clean border around the legend labels
)

# 8. Final formatting
ax.grid(True)
ax.set_title("Polar Histogram of Hue Angles (wt & exp Subsets)", pad=20, weight="bold")

plt.show()
