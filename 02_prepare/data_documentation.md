# Phase 2: Prepare — Data Documentation & ROCCC Audit

## 1. Data Source & Licensing
* **Dataset Name:** Divvy / Cyclistic Historical Trip Data (12-Month Rolling Window)
* **Provider:** Motivate International Inc. / City of Chicago Divvy Bike-Share Program
* **License:** Public data made available under the [Divvy Data License Agreement](https://divvybikes.com).
* **Storage Format:** 12 monthly comma-separated value (`.csv`) files consolidated into a local SQLite database (`bike.db`, table: `rides`) totaling **`5,860,568` raw records**.

---

## 2. Schema & Field Definitions (`rides` Table)
Each row in the raw dataset represents **one recorded bike or scooter trip** (`grain = 1 trip`):

| Column Name | Raw Data Type | Description | Notes / Quality Observations |
| :--- | :--- | :--- | :--- |
| `ride_id` | `TEXT` | Unique 16-character alphanumeric trip identifier | Primary key; verified 100% unique across all 5.86M rows |
| `rideable_type` | `TEXT` | Vehicle category (`classic_bike`, `electric_bike`, `electric_scooter`) | Clean categorical values; no nulls |
| `started_at` | `TEXT` | Trip start timestamp (`YYYY-MM-DD HH:MM:SS`) | Parsed via `unixepoch()` in SQLite to compute exact duration |
| `ended_at` | `TEXT` | Trip end timestamp (`YYYY-MM-DD HH:MM:SS`) | Contains `723` records where `ended_at <= started_at` |
| `start_station_name` | `TEXT` | Name of origin docking station | `1,073,951` rows (`18.33%`) missing due to dockless e-bike lockups |
| `start_station_id` | `TEXT` | Alphanumeric ID of origin station | Inconsistent formatting across legacy vs. newer stations |
| `end_station_name` | `TEXT` | Name of destination docking station | `1,104,653` rows (`18.85%`) missing due to dockless lockups |
| `end_station_id` | `TEXT` | Alphanumeric ID of destination station | Corresponds directly to `end_station_name` |
| `start_lat` | `REAL` | Starting latitude coordinate | Validated within Chicago bounding box |
| `start_lng` | `REAL` | Starting longitude coordinate | Validated within Chicago bounding box |
| `end_lat` | `REAL` | Ending latitude coordinate | Contains nulls on incomplete/abandoned trips |
| `end_lng` | `REAL` | Ending longitude coordinate | Contains nulls on incomplete/abandoned trips |
| `member_casual` | `TEXT` | Rider subscription status (`member` or `casual`) | Clean binary classification (`member` = annual; `casual` = single/day pass) |

---

## 3. ROCCC Data Integrity Evaluation
* **Reliable:** High reliability. Data is generated automatically by GPS-enabled smart bikes and electronic docking stations rather than manual entry.
* **Original:** First-party operational telemetry published directly by the bike-share operator.
* **Comprehensive:** Covers all recorded trips across the entire Chicago metropolitan network over a full 12-month seasonal cycle (`5,860,568` total trips).
* **Current:** Reflects recent multi-modal fleet operations, including classic bikes, electric bikes, and electric scooters.
* **Cited:** Officially licensed and publicly accessible for non-commercial analytical case studies.

---

## 4. Privacy, Bias & Analytical Limitations
1. **Stripped Personally Identifiable Information (PII):** To protect rider privacy, user IDs, names, addresses, and payment card hashes are removed. Consequently, each `ride_id` is treated as an independent trip; individual repeat-purchase frequency cannot be tracked directly without internal CRM logs.
2. **Dockless E-Bike Station Nulls (`18.33%` – `18.85%`):** Electric bikes and scooters in Chicago can be locked to public bike racks outside official stations, leaving `start_station_name` or `end_station_name` blank. Because station-level geographic targeting is a core project deliverable, records with missing station names were filtered out during Phase 3 cleaning (`4,168,600` clean rows retained) after confirming missingness was evenly distributed across rider types.
