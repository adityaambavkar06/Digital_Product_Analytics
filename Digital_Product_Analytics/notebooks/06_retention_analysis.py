
import pandas as pd

# 1. LOAD CLEANED EVENTS DATA

events = pd.read_csv(
    r"D:\Digital_Product_Analytics\output\cleaned_data\cleaned_events.csv"
)

print("Events Dataset Loaded Successfully")


# 2. CONVERT EVENT TIMESTAMP

events["Event_Timestamp"] = pd.to_datetime(
    events["Event_Timestamp"]
)


# 3. EXTRACT EVENT DATE

events["Event_Date"] = events["Event_Timestamp"].dt.date


# 4. FIND FIRST OBSERVED ACTIVITY DATE FOR EACH USER

first_activity = events.groupby("User_ID")["Event_Date"].min()

print("\nFirst Activity Date - First 10 Users:")
print(first_activity.head(10))


# 5. ADD FIRST ACTIVITY DATE TO EVENTS

events["First_Activity_Date"] = events["User_ID"].map(
    first_activity
)


# 6. CALCULATE DAYS AFTER FIRST ACTIVITY

events["Days_After_First_Activity"] = (
    pd.to_datetime(events["Event_Date"]) -
    pd.to_datetime(events["First_Activity_Date"])
).dt.days


# 7. FIND DATASET END DATE

dataset_end_date = events["Event_Date"].max()

print("\nDataset End Date:")
print(dataset_end_date)


# 8. CREATE RETENTION CALCULATION FUNCTION

def calculate_retention(days):

    # Users who have enough observation time
    last_eligible_date = (
        pd.Timestamp(dataset_end_date) -
        pd.Timedelta(days=days)
    ).date()

    eligible_users = first_activity[
        first_activity <= last_eligible_date
    ].index

    total_eligible_users = len(eligible_users)

    # Users active exactly on the selected day
    returned_users = events[
        (events["Days_After_First_Activity"] == days) &
        (events["User_ID"].isin(eligible_users))
    ]["User_ID"].nunique()

    if total_eligible_users == 0:
        return 0, 0, 0

    retention_rate = (
        returned_users / total_eligible_users
    ) * 100

    return (
        total_eligible_users,
        returned_users,
        retention_rate
    )


# 9. DAY 1 RETENTION

day_1_total, day_1_returned, day_1_rate = calculate_retention(1)

print("\nDAY 1 RETENTION")
print("Eligible Users:", day_1_total)
print("Returned Users:", day_1_returned)
print("Retention Rate:", round(day_1_rate, 2), "%")


# 10. DAY 7 RETENTION

day_7_total, day_7_returned, day_7_rate = calculate_retention(7)

print("\nDAY 7 RETENTION")
print("Eligible Users:", day_7_total)
print("Returned Users:", day_7_returned)
print("Retention Rate:", round(day_7_rate, 2), "%")


# 11. DAY 30 RETENTION

day_30_total, day_30_returned, day_30_rate = calculate_retention(30)

print("\nDAY 30 RETENTION")
print("Eligible Users:", day_30_total)
print("Returned Users:", day_30_returned)
print("Retention Rate:", round(day_30_rate, 2), "%")


# 12. CREATE RETENTION SUMMARY

retention_summary = pd.DataFrame({
    "Retention_Day": ["Day 1", "Day 7", "Day 30"],
    "Eligible_Users": [
        day_1_total,
        day_7_total,
        day_30_total
    ],
    "Returned_Users": [
        day_1_returned,
        day_7_returned,
        day_30_returned
    ],
    "Retention_Rate": [
        day_1_rate,
        day_7_rate,
        day_30_rate
    ]
})

print("\nRETENTION SUMMARY")
print(retention_summary.round(2))


print("\nRETENTION ANALYSIS COMPLETED")
