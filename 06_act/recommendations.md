# Phase 6: Act — Strategic Recommendations & Next Steps

## 1. Executive Summary
Analysis of **4,168,600 cleaned Cyclistic trips** (`2,662,344` annual member rides vs. `1,506,256` casual rides) demonstrates that annual members and casual riders use the network for fundamentally different purposes:

* **Annual Members (`63.87%` of rides):** Rely on Cyclistic as a daily commuter utility—peaking mid-week on **Wednesday (`442,753` rides)** and during rush hours at **8:00 AM (`192,194`)** and **5:00 PM (`291,128`)**, with short point-to-point trips averaging **12.56 minutes** (median: **8.90 mins**) near downtown transit hubs like *Kingsbury St & Kinzie St* (`26,602` rides).
* **Casual Riders (`36.13%` of rides):** Use Cyclistic primarily for weekend recreation and warm-weather sightseeing—generating **38.36% (`577,854` rides)** of all casual trips on **Saturdays (`314,469`)** and **Sundays (`263,385`)**, riding **92.6% longer** on average (**24.19 minutes**; median: **13.57 mins**), surging **13x** from January (`17,372`) to July (`230,169`), and clustering heavily along lakefront landmarks.

Rather than marketing an annual pass as a daily weekday commuting tool to leisure riders, Cyclistic should align its membership tiers, station signage, and seasonal promotions with proven casual riding behavior.

---

## 2. Top 3 Data-Backed Recommendations

### Recommendation 1: Introduce a "Weekend & Spring/Summer Seasonal" Membership Tier
* **Data Insight:** Casual ridership is heavily concentrated in both time and season—**69.20% (`1,042,392` rides)** of all casual trips occur between **May and September**, and **38.36%** happen on **Saturdays and Sundays**, whereas winter ridership drops by more than 90% in January (`17,372` rides). Casual riders who do not commute on weekdays or ride in winter face a high psychological barrier to paying for a 12-month full-access subscription.
* **Proposed Action:** Launch two bridge membership options with a seamless one-click upgrade to a full annual plan:
  1. **6-Month Spring/Summer Pass (April–September):** Covers the peak 6-month recreational window at a lower upfront price than a full 12-month membership.
  2. **Weekend-Only Pass (Friday–Sunday):** Grants unlimited 45-minute rides on weekends, targeting the `577,854` weekend casual trips.
* **Expected Impact:** Converts price-sensitive local weekend and warm-weather riders into recurring subscribers while capturing predictable upfront subscription revenue.

### Recommendation 2: Deploy Geo-Targeted Ads at Top Lakefront & Park Stations
* **Data Insight:** Casual trips cluster disproportionately around major waterfront and park hubs—led by **Streeter Dr & Grand Ave (`47,857` rides; avg `35.77 mins`)**, **DuSable Lake Shore Dr & Monroe St (`31,829` rides; avg `34.79 mins`)**, **Michigan Ave & Oak St (`23,122` rides; avg `37.94 mins`)**, and **Millennium Park (`20,635` rides; avg `38.86 mins`)**. Furthermore, casual classic bike rides average **29.00 minutes**, while casual riders logged **541,215 trips** on electric bikes (`515,936`) and electric scooters (`25,279`), where single-ride unlock fees and per-minute charges accumulate rapidly.
* **Proposed Action:** Install physical **QR-code signage** on docking kiosks and trigger **geo-fenced in-app push notifications** at the Top 10 casual start stations. Messaging should highlight immediate cost savings: *"Taking a 35-minute lakefront ride or unlocking an e-bike? Two single rides cost nearly as much as a full month of unlimited member rides with free unlocks."*
* **Expected Impact:** Reaches high-volume recreational riders at the exact point of rental with a clear, personalized financial comparison.

### Recommendation 3: Launch an April 1st "3-Ride Conversion" In-App Campaign
* **Data Insight:** Casual ridership experiences its steepest month-over-month surge between **April (`92,234` rides) and May (`164,420` rides — a `+78.3%` jump)**, while afternoon demand builds steadily between **12:00 PM and 6:00 PM** (`49.57%` of all casual trips). Because public logs strip personally identifiable information (PII), Cyclistic's internal marketing team must use internal app account histories to identify repeat casual riders early in spring.
* **Proposed Action:** Roll out an automated digital promotion starting **April 1st** targeting casual app users who complete **3 or more rides within a 30-day window**. Offer them a limited-time **20% discount on their first annual or seasonal pass** (or credit the cost of their last three single-ride passes toward an annual upgrade).
* **Expected Impact:** Captures high-intent repeat local riders right before the May–August summer surge, maximizing subscriber lifetime value.

---

## 3. Implementation Roadmap & Success Metrics (KPIs)
1. **Pilot Phase (Days 1–30 — March/April):** Deploy QR signage and geo-fenced mobile notifications at the top 5 lakefront stations (*Streeter Dr & Grand Ave*, *DuSable Lake Shore Dr & Monroe St*, *Michigan Ave & Oak St*, *DuSable Lake Shore Dr & North Blvd*, and *Millennium Park*), using the next 5 stations as an A/B control group.
2. **Seasonal Rollout (Days 31–90 — April/May):** Launch the automated April 1st "3-Ride Conversion" email/in-app offer and introduce the Weekend / Spring-Summer pass tiers.
3. **Key Performance Indicators (KPIs) to Track:**
   * **Casual-to-Member Conversion Rate:** Percentage of active single-ride and day-pass accounts upgrading to an annual or seasonal membership.
   * **Station & QR Attribution:** Promo code redemptions and QR scan-to-signup conversions across the pilot lakefront stations vs. control stations.
   * **E-Bike & Scooter Upgrade Share:** Conversion rate among repeat casual electric bike (`515,936` rides) and electric scooter (`25,279` rides) users.
