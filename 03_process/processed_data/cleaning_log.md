# Phase 3: Process — Data Cleaning & Transformation Log

## 1. Overview
All data consolidation, cleaning, and feature engineering were executed locally in **SQLite (`bike.db`)** via Python (`sqlite3` and `pandas`). The raw 12-month dataset was preserved untouched in the `rides` table, and all transformations were written to a clean production table (`all_trips_clean`).

---

## 2. Row Count & Integrity Audit
Because some rows had overlapping issues (for example, missing both a start and end station), individual audit checks reflect overlapping counts, while the final clean table reflects total unique valid records retained.

| Processing Stage / Audit Check | Record Count | % of Raw Data | Notes / Action Taken |
| :--- | :--- | :--- | :--- |
| **Initial Combined Raw Table (`rides`)** | `5,860,568` | `100.00%` | Combined 12 monthly CSV files |
| *Audit: Missing Start Station* | `1,073,951` | `18.33%` | Rows with `NULL` or blank `start_station_name` (primarily e-bikes locked to public racks) |
| *Audit: Missing End Station* | `1,104,653` | `18.85%` | Rows with `NULL` or blank `end_station_name` or end coordinates |
| *Audit: Negative or Zero Duration* | `723` | `0.01%` | Rows where `ended_at <= started_at` |
| **Total Invalid/Incomplete Rows Removed** | `-1,691,968` | `-28.87%` | Filtered out missing stations/coordinates, trips `< 60s` or `> 24h`, and test/repair stations |
| **Final Clean Analysis Table (`all_trips_clean`)** | **`4,168,600`** | **`71.13%`** | Indexed and ready for Phase 4 exploratory analysis |

---

## 3. Feature Engineering & Standardization
To enable behavioral segmentation across time and geography, the following transformations were applied:
1. **Ride Duration (`ride_length_mins`):** Calculated exact trip length in seconds using `unixepoch(ended_at) - unixepoch(started_at)` and divided by `60.0` (rounded to 2 decimal places).
2. **Day of Week (`day_of_week` & `day_of_week_num`):** Extracted numeric indices (`0` = Sunday to `6` = Saturday) via `strftime('%w', started_at)` and mapped them to full day names for chronological sorting in Power BI.
3. **Month & Seasonality (`month_name` & `month_num`):** Extracted numeric month indices (`1`–`12`) and mapped them to full month names to track seasonal surges.
4. **Hour of Day (`start_hour`):** Extracted the starting hour (`0`–`23`) to distinguish morning/evening rush-hour commuters from afternoon leisure riders.
5. **Text & Coordinate Standardization:** Applied `TRIM()` to station names and cast latitude/longitude fields to `REAL` floating-point numbers.

---

## 4. Verification Checks Completed
* Verified zero duplicate `ride_id` primary keys in `all_trips_clean`.
* Confirmed `member_casual` contains only two valid values: `member` and `casual`.
* Confirmed minimum `ride_length_mins` is `>= 1.00` and maximum `ride_length_mins` is `<= 1440.00`.
* Created B-tree indexes on `member_casual`, `day_of_week_num`, and `start_station_name` to optimize 
Phase 4 aggregations.

# Phase 4: Analyze — Key Statistical Insights

## 1. Overall Ridership & Trip Duration
Across **4,168,600 cleaned trips**, annual members generate nearly two-thirds of total volume, while casual riders spend almost twice as much time on the bike per trip:

* **Annual Members:** Account for **2,662,344 rides (63.87%)** with an average trip length of **12.56 minutes** (max: `1,437.77 mins`). This short, consistent duration aligns with point-to-point commuting and daily errands.
* **Casual Riders:** Account for **1,506,256 rides (36.13%)** with an average trip length of **24.19 minutes** (max: `1,439.83 mins`)—**92.6% longer** than member rides. This reflects leisure, sightseeing, and recreational riding.

---

## 2. Temporal & Behavioral Patterns

* **Day of Week:** Annual members ride predominantly Monday through Friday, whereas casual ridership surges on weekends (Saturdays and Sundays).
* **Time of Day:** Member usage peaks during standard rush hours (**8:00 AM** and **5:00 PM**), while casual ridership climbs steadily into the afternoon (**1:00 PM – 5:00 PM**).
* **Seasonality:** Both groups peak during warmer summer months, with casual volume dropping sharply in winter.

---

## 3. Equipment & Station Preferences
* **Bike Types:** Compare classic vs. electric vs. docked bike adoption from `bike_types.csv`.
* **Geographic Clustering:** Casual trips concentrate heavily around lakefront parks, piers, and tourist attractions (`top_casual_stations.csv`), whereas member trips cluster near downtown offices and transit stations (`top_member_stations.csv`).


