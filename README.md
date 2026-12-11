
# Cyclistic Bike-Share Analysis

A Google Data Analytics capstone project that examines how annual members and casual riders use the Cyclistic bike-share service, and what that means for membership and marketing decisions.

## Business question

How do annual members and casual riders use Cyclistic differently, and how can those differences guide marketing toward converting casual riders into members?

## Tools

- Python (pandas)
- SQLite for storage and cleaning
- Matplotlib and Seaborn for visuals 

## Data

The project uses the 12 monthly Cyclistic trip files. The raw CSVs are not stored in this repository because of their size. See `02_prepare/data_documentation.md` for download instructions.

## How to reproduce

1. Clone the repository and create a Python environment:

   ```
   git clone <repository-url>
   cd <repository-name>
   python -m venv .venv
   source .venv/bin/activate   
   pip install pandas seaborn matplotlib
---

## Repository Structure
```
cyclistic-bike-share-analysis/
├── README.md                          
├── 01_Ask/
│   └── business_task.md               
├── 02_Prepare/
│   ├── raw_data/                      
│   └── data_documentation.md          
├── 03_Process/
│   ├── 01_data_cleaning.ipynb           
│   └── cleaning_log.md                
├── 04_Analyze/
│   ├── 02_exploratory_analysis.sql    
│   ├── summary_tables/                
│   └── key_insights.md                
├── 05_Share/
│   ├── charts/                        
│   └── cyclistic_presentation.pdf     
└── 06_Act/
    └── recommendations.md             
```

---

## Key Findings
* **Majority Member Volume, High Casual Opportunity:** Across **4,168,600 cleaned trips**, annual members account for **63.87% (2,662,344 rides)** and casual riders account for **36.13% (1,506,256 rides)**.
* **Nearly 2x Longer Trip Durations:** Casual riders average **24.19 minutes** per trip compared to **12.56 minutes** for annual members (**92.6% longer**), reflecting leisure and sightseeing behavior rather than quick point-to-point transit.
* **Weekday Commuters vs. Weekend Explorers:** Member rides peak Tuesday through Thursday during rush hours (**8:00 AM** and **5:00 PM**), whereas casual ridership surges on weekends and peaks in the afternoon (**1:00 PM – 5:00 PM**).
* **Geographic Clustering:** Casual riders concentrate heavily along lakefront parks, museums, and piers, while members start trips near downtown office districts and commuter rail stations.


## Day-of-Week Trends: Weekday Commuters vs. Weekend Explorers
Segmenting ride volume and duration across the seven days of the week (`rides_by_day.csv`) highlights two distinct usage patterns:

* **Saturday & Sunday Casual Surge:** Casual ridership peaks on **Saturday (`314,469` rides)** and **Sunday (`263,385` rides)**, with those two days alone generating **38.36% (`577,854` rides)** of all casual trips for the entire year. On Saturday, casual volume nearly equals annual member volume (`314,469` vs. `329,382`).
* **Mid-Week Member Dominance:** Annual member trips peak Tuesday through Thursday—led by **Wednesday (`442,753` rides)** and **Tuesday (`417,783` rides)**—when members outnumber casual riders by nearly **2.5 to 1**.
* **Weekend Duration Spike:** Both groups ride slightly longer on weekends, with casual riders peaking at **27.81 minutes on Sunday** and **27.44 minutes on Saturday** (compared to ~21 minutes mid-week), while member duration edges up from ~12 minutes on weekdays to **14.14 minutes on Saturday**.



## Data Source & Cleaning Process
* **Data Source:** Publicly available historical trip data provided by Motivate International Inc. under the [Divvy Data License Agreement](https://divvybikes.com)  (https://divvy-tripdata.s3.amazonaws.com/index.html).
* **ROCCC Verification:** The dataset is Reliable, Original, Comprehensive, Current, and Cited. Due to privacy rules, personally identifiable information (PII) is excluded, meaning repeat rides by the same casual user cannot be linked to a single credit card.
* **Cleaning Summary:** 
  * Combined 12 monthly CSVs totaling **[5,860,568]** raw rows.
  * Removed **[2,179,327]** rows with missing station names/coordinates, internal maintenance/test stations, rides shorter than 1 minute (false starts), and rides longer than 24 hours (lost/stolen bikes).
  * Engineered `ride_length_mins`, `day_of_week`, `month_name`, and `start_hour` columns.

---

## 5. Top Strategic Recommendations
1. **Introduce a Weekend & Seasonal Membership Tier:** Create a lower-cost *Weekend-Only* or *Summer Pass* option tailored to leisure riders who rarely ride Monday–Friday.
2. **Geo-Targeted Station & In-App Campaigns:** Place QR-code signage and trigger geo-fenced mobile ads at the top 10 casual waterfront stations showing riders how an annual pass pays for itself after just a few 30-minute rides.
3. **Spring "Multi-Ride" Conversion Offer:** Launch a targeted promotional campaign in April and May offering a discounted first month to casual riders who complete 3 or more rides within a 30-day window.

## Connect
- Email: muwanguzikevo@gmail.com
- LinkedIn: [Miiro Felix](https://www.linkedin.com/in/mjoel-felix/)
- Certificate/Badge : [credly](https://www.credly.com/badges/92e08542-cca6-4740-b342-ac7b2a7189cd)