# Digital Product Performance & User Engagement Analytics

## Project Overview

This project focuses on analysing mobile application performance, user behaviour, engagement, retention, and subscription conversion.

The goal is to understand how users interact with different application features, identify user engagement patterns, analyse subscription conversion, and generate actionable business insights.

A simulated mobile productivity application dataset was created for this project.

## Project Objectives

- Analyse overall product performance and user activity.
- Measure Daily Active Users (DAU), Weekly Active Users (WAU), and Monthly Active Users (MAU).
- Identify popular application features.
- Analyse session activity and user engagement.
- Calculate Day 1, Day 7, and Day 30 user retention.
- Analyse the subscription conversion funnel.
- Identify user drop-off points.
- Build interactive dashboards to communicate business insights.

## Tools and Technologies

- **Python:** Data cleaning and analysis
- **Pandas:** Data manipulation and analysis
- **NumPy:** Numerical operations
- **Matplotlib:** Data visualisation
- **Seaborn:** Statistical visualisation
- **MySQL:** Database management and SQL analysis
- **Microsoft Excel:** Data analysis and dashboard creation
- **Power BI:** Interactive business intelligence dashboards

## Dataset Information

The project uses simulated data representing a mobile productivity application.

### 1. Mobile App Events

- 12,083 event records
- 13 columns
- Contains user activity, session information, event types, feature interactions, devices, countries, and subscription information.

### 2. Mobile App Users

- 1,500 user records
- 7 columns
- Contains account creation dates, device information, country, acquisition channel, and subscription plan.

### Event Types

- app_open
- app_close
- sign_up
- onboarding_complete
- feature_view
- feature_click
- search
- subscription_view
- subscription_purchase
- notification_click
- help_view
- profile_update

**Note:** The dataset is simulated and does not represent actual users or a real company's application.

## Project Workflow

### Phase 1: Data Understanding
- Loaded the datasets using Pandas.
- Examined dataset structure and dimensions.
- Checked data types and missing values.
- Analysed basic statistical information.

### Phase 2: Data Cleaning
- Checked and removed duplicate records where applicable.
- Validated timestamps and user IDs.
- Checked missing values and invalid records.
- Created cleaned datasets for further analysis.

### Phase 3: Exploratory Data Analysis
- Analysed event distribution.
- Examined monthly application activity.
- Identified popular application features.
- Analysed country-wise and acquisition-channel activity.

### Phase 4: User Engagement Analysis
- Calculated Daily Active Users (DAU).
- Calculated Weekly Active Users (WAU).
- Calculated Monthly Active Users (MAU).
- Examined user activity patterns.

### Phase 5: Session Analysis
- Analysed total sessions.
- Calculated average events per session.
- Examined session activity patterns.
- Analysed observed session activity spans.

### Phase 6: User Retention Analysis
- Calculated Day 1 retention.
- Calculated Day 7 retention.
- Calculated Day 30 retention.
- Identified returning users.

Retention calculations use each user's first observed event as the starting point because some account creation dates are missing. Retention represents activity on the exact target day.

### Phase 7: Conversion Funnel Analysis
- Analysed user sign-ups.
- Examined onboarding completion.
- Measured feature usage.
- Analysed subscription views.
- Measured subscription purchases.
- Identified conversion rates and drop-offs.

### Phase 8: Export Analysis Results
- Exported important analysis results into CSV files.
- Prepared data for Excel, MySQL, and Power BI.

### Phase 9: SQL Analysis
- Created a MySQL database.
- Imported cleaned datasets.
- Performed KPI analysis.
- Conducted product performance analysis.
- Analysed user engagement and retention.
- Implemented conversion funnel analysis.

### Phase 10: Excel Dashboard
Created an Excel dashboard to present:
- Product KPIs
- Monthly performance
- Feature performance
- User retention
- User conversion funnel

### Phase 11: Power BI Dashboard
Created interactive dashboards with five report pages:

1. **Product Overview**
   - Overall product KPIs
   - Monthly active users
   - Monthly product activity
   - Feature views vs clicks
   - Subscription plan distribution

2. **User Engagement**
   - Average DAU, WAU, and MAU
   - Daily active users trend
   - Weekly active users trend
   - Monthly active users trend
   - User activity by device
   - User activity by country

3. **Retention Analysis**
   - Retention summary
   - Day 1, Day 7, and Day 30 retention
   - Eligible vs retained users

4. **Conversion Analysis**
   - User conversion funnel
   - Conversion rate by stage
   - User drop-off by stage

5. **Product Performance**
   - Feature views vs clicks
   - Subscription plan distribution
   - Total purchases
   - Total purchase value
   - Average purchase value

## Key Project Results

| Metric | Result |
|---|---:|
| Total Events | 12,083 |
| Total Users | 1,500 |
| Total Sessions | 2,512 |
| Total Sign-ups | 1,185 |
| Unique Purchasers | 135 |
| Purchase Conversion Rate | 11.39% |
| Average DAU | 13.81 |
| Average WAU | 88.96 |
| Average MAU | 356.33 |
| Recorded Purchase Event Value | $1,568.65 |

### Retention Results

| Retention Period | Retention Rate |
|---|---:|
| Day 1 | 2.41% |
| Day 7 | 1.59% |
| Day 30 | 0.96% |

### Conversion Funnel Results

| Conversion Stage | Users |
|---|---:|
| Sign Up | 1,185 |
| Onboarding | 982 |
| Feature Usage | 931 |
| Subscription View | 413 |
| Subscription Purchase | 98 |

The sequential funnel purchase conversion rate is 8.27%. The overall unique purchaser-to-sign-up ratio is 11.39%. These are different calculations.

## Project Folder Structure

```text
Digital_Product_Analytics/
│
├── dataset/
│   ├── mobile_app_events.csv
│   ├── mobile_app_users.csv
│   └── data_dictionary.csv
│
├── notebooks/
│   ├── 01_data_understanding.py
│   ├── 02_data_cleaning.py
│   ├── 03_basic_eda.py
│   ├── 04_user_engagement_analysis.py
│   ├── 05_session_analysis.py
│   ├── 06_retention_analysis.py
│   ├── 07_conversion_analysis.py
│   └── 08_export_analysis_results.py
│
├── sql/
│   ├── 01_database_and_tables.sql
│   ├── 02_data_import_and_validation.sql
│   ├── 03_product_performance_analysis.sql
│   ├── 04_user_engagement_analysis.sql
│   ├── 05_retention_analysis.sql
│   └── 06_conversion_funnel_analysis.sql
│
├── output/
│   ├── cleaned_data/
│   └── analysis_results/
│
├── excel/
│   └── Digital_Product_Analytics.xlsx
│
├── power_bi/
│   └── Digital_Product_Analytics_Dashboard.pbix
│
└── README.md
```

## How to Run the Project

### Python

1. Install Python.
2. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

3. Run the Python scripts in the notebooks folder in numerical order.

### MySQL

1. Create the database using the SQL scripts.
2. Import the cleaned CSV datasets.
3. Execute the SQL analysis scripts.

### Excel

Open `Digital_Product_Analytics.xlsx` to explore the analysis results and dashboard.

### Power BI

Open `Digital_Product_Analytics_Dashboard.pbix` using Power BI Desktop to explore the interactive dashboards.

## Skills Demonstrated

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Data Manipulation
- SQL Queries and Database Management
- KPI Development
- User Behaviour Analysis
- Product Analytics
- User Engagement Analysis
- Retention Analysis
- Conversion Funnel Analysis
- Data Visualisation
- Business Intelligence
- Dashboard Development

## Conclusion

This project demonstrates an end-to-end product analytics workflow, starting from simulated raw data and data cleaning to SQL analysis, Excel reporting, and interactive Power BI dashboards.

It provides practical experience in analysing digital product performance, understanding user behaviour, measuring engagement, and identifying opportunities for product improvement.

---

**Project Category:** Data Analytics / Business Analytics / Product Analytics

**Project Role:** Product Analytics Developer

**Dataset:** Simulated Mobile Application Dataset
