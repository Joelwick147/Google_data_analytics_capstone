import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Setup folders and global styling
os.makedirs("05_share/charts", exist_ok=True)
plt.rcParams["font.sans-serif"] = "Arial"
plt.rcParams["axes.edgecolor"] = "#CCCCCC"
plt.rcParams["axes.linewidth"] = 0.8

MEMBER_COLOR = "#1B365D" 
CASUAL_COLOR = "#E05A47" 

# Load summary tables
by_day = pd.read_csv("04_analyze/summary_tables/rides_by_day.csv")
by_hour = pd.read_csv("04_analyze/summary_tables/rides_by_hour.csv")
top_casual = pd.read_csv("04_analyze/summary_tables/top_casual_stations.csv")


# CHART 1: Total Rides by Day of Week (Grouped Bar Chart)

day_pivot = by_day.pivot(index=["day_of_week_num", "day_of_week"], columns="member_casual", values="total_rides").reset_index()
day_pivot = day_pivot.sort_values("day_of_week_num")

x = np.arange(len(day_pivot))
width = 0.38

fig, ax = plt.subplots(figsize=(10, 5.5))
bars_member = ax.bar(x - width/2, day_pivot["member"], width, label="Annual Member", color=MEMBER_COLOR)
bars_casual = ax.bar(x + width/2, day_pivot["casual"], width, label="Casual Rider", color=CASUAL_COLOR)

ax.set_title("Total Rides by Day of Week: Weekday Commuters vs. Weekend Explorers", fontsize=13, fontweight="bold", pad=15)
ax.set_ylabel("Total Rides", fontsize=11)
ax.set_xticks(x)
ax.set_xticklabels(day_pivot["day_of_week"], fontsize=10)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda val, pos: f"{int(val/1000)}K"))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(frameon=False, fontsize=10)

plt.tight_layout()
plt.savefig("05_share/charts/01_rides_by_day.png", dpi=300)
plt.show()


# CHART 2: Average Ride Duration by Day of Week (Line Chart)

dur_pivot = by_day.pivot(index=["day_of_week_num", "day_of_week"], columns="member_casual", values="avg_ride_mins").reset_index()
dur_pivot = dur_pivot.sort_values("day_of_week_num")

fig, ax = plt.subplots(figsize=(10, 5.5))
ax.plot(dur_pivot["day_of_week"], dur_pivot["casual"], marker="o", linewidth=2.5, color=CASUAL_COLOR, label="Casual Rider")
ax.plot(dur_pivot["day_of_week"], dur_pivot["member"], marker="o", linewidth=2.5, color=MEMBER_COLOR, label="Annual Member")

# Add data labels
for i, txt in enumerate(dur_pivot["casual"]):
    ax.annotate(f"{txt:.1f}m", (dur_pivot["day_of_week"].iloc[i], txt), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9, color=CASUAL_COLOR, fontweight="bold")
for i, txt in enumerate(dur_pivot["member"]):
    ax.annotate(f"{txt:.1f}m", (dur_pivot["day_of_week"].iloc[i], txt), textcoords="offset points", xytext=(0, -14), ha="center", fontsize=9, color=MEMBER_COLOR, fontweight="bold")

ax.set_title("Average Ride Duration by Day of Week (Minutes)", fontsize=13, fontweight="bold", pad=15)
ax.set_ylabel("Average Duration (Minutes)", fontsize=11)
ax.set_ylim(0, 33)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(frameon=False, fontsize=10)

plt.tight_layout()
plt.savefig("05_share/charts/02_duration_by_day.png", dpi=300)
plt.show()


# CHART 3: Hourly Demand Curve (24-Hour Cycle)

hour_pivot = by_hour.pivot(index="start_hour", columns="member_casual", values="total_rides").reset_index().sort_values("start_hour")

fig, ax = plt.subplots(figsize=(10, 5.5))
ax.plot(hour_pivot["start_hour"], hour_pivot["member"], marker="o", markersize=5, linewidth=2.5, color=MEMBER_COLOR, label="Annual Member")
ax.plot(hour_pivot["start_hour"], hour_pivot["casual"], marker="o", markersize=5, linewidth=2.5, color=CASUAL_COLOR, label="Casual Rider")

# Annotate commuter peaks
ax.annotate("8 AM Spike\n(192K)", xy=(8, 192194), xytext=(5.5, 225000),
            arrowprops=dict(arrowstyle="->", color=MEMBER_COLOR), fontsize=9, fontweight="bold", color=MEMBER_COLOR)
ax.annotate("5 PM Peak\n(291K)", xy=(17, 291128), xytext=(13.5, 285000),
            arrowprops=dict(arrowstyle="->", color=MEMBER_COLOR), fontsize=9, fontweight="bold", color=MEMBER_COLOR)

ax.set_title("Hourly Demand Curve: Commute Spikes vs. Afternoon Leisure", fontsize=13, fontweight="bold", pad=15)
ax.set_xlabel("Hour of Day (0 = Midnight, 17 = 5:00 PM)", fontsize=11)
ax.set_ylabel("Total Rides", fontsize=11)
ax.set_xticks(range(0, 24))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda val, pos: f"{int(val/1000)}K"))
ax.grid(True, linestyle="--", alpha=0.4)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(frameon=False, fontsize=10)

plt.tight_layout()
plt.savefig("05_share/charts/03_hourly_demand.png", dpi=300)
plt.show()


# CHART 4: Top 10 Casual Start Stations (Horizontal Bar Chart)

top_casual_sorted = top_casual.sort_values("total_casual_rides", ascending=True)

fig, ax = plt.subplots(figsize=(10, 5.5))
bars = ax.barh(top_casual_sorted["start_station_name"], top_casual_sorted["total_casual_rides"], color=CASUAL_COLOR, height=0.65)

# Add value labels at the end of each bar
for bar in bars:
    width_val = bar.get_width()
    ax.annotate(f" {int(width_val):,}",
                xy=(width_val, bar.get_y() + bar.get_height()/2),
                va="center", ha="left", fontsize=9, fontweight="bold", color="#333333")

ax.set_title("Top Casual Rider Start Stations (Lakefront & Tourist Hotspots)", fontsize=13, fontweight="bold", pad=15)
ax.set_xlabel("Total Casual Rides", fontsize=11)
ax.set_xlim(0, top_casual_sorted["total_casual_rides"].max() * 1.15)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda val, pos: f"{int(val/1000)}K"))
ax.grid(axis="x", linestyle="--", alpha=0.5)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("05_share/charts/04_top_casual_stations.png", dpi=300)
plt.show()



# CHART 5: Monthly Seasonality Trend (Summer Surge vs. Year-Round Utility)

by_month = pd.read_csv("04_analyze/summary_tables/rides_by_month.csv")
month_pivot = by_month.pivot(index=["month_num", "month_name"], columns="member_casual", values="total_rides").reset_index()
month_pivot = month_pivot.sort_values("month_num")

# Shorten month names to 3 letters (Jan, Feb, Mar...) for cleaner X-axis labels
month_pivot["month_short"] = month_pivot["month_name"].str[:3]

fig, ax = plt.subplots(figsize=(10, 5.5))

# Shade the May - September peak season (indices 4 to 8)
ax.axvspan(4, 8, color="#F4A261", alpha=0.15, label="Peak Leisure Window (May–Sep)")

ax.plot(month_pivot["month_short"], month_pivot["member"], marker="o", linewidth=2.5, color=MEMBER_COLOR, label="Annual Member")
ax.plot(month_pivot["month_short"], month_pivot["casual"], marker="o", linewidth=2.5, color=CASUAL_COLOR, label="Casual Rider")

# Annotate peak months
ax.annotate("July Casual Peak\n(230K)", xy=(6, 230169), xytext=(4.3, 245000),
            arrowprops=dict(arrowstyle="->", color=CASUAL_COLOR), fontsize=9, fontweight="bold", color=CASUAL_COLOR)
ax.annotate("Sep Member Peak\n(319K)", xy=(8, 319103), xytext=(8.6, 315000),
            arrowprops=dict(arrowstyle="->", color=MEMBER_COLOR), fontsize=9, fontweight="bold", color=MEMBER_COLOR)

ax.set_title("Monthly Seasonality: 13x Casual Summer Surge vs. Resilient Member Transit", fontsize=13, fontweight="bold", pad=15)
ax.set_ylabel("Total Rides", fontsize=11)
ax.set_ylim(0, 360000)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda val, pos: f"{int(val/1000)}K"))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(frameon=False, fontsize=10, loc="upper left")

plt.tight_layout()
plt.savefig("05_share/charts/05_monthly_seasonality.png", dpi=300)
plt.show()