
import pandas as pd

# 1. LOAD CLEANED DATASETS

events = pd.read_csv(
    r"D:\Digital_Product_Analytics\output\cleaned_data\cleaned_events.csv"
)

users = pd.read_csv(
    r"D:\Digital_Product_Analytics\output\cleaned_data\cleaned_users.csv"
)

print("Cleaned Datasets Loaded Successfully")


# 2. CHECK DATASET SHAPES

print("\nEvents Shape:")
print(events.shape)

print("\nUsers Shape:")
print(users.shape)


# 3. TOTAL EVENTS AND USERS

print("\nTotal Events:")
print(len(events))

print("\nTotal Users:")
print(users["User_ID"].nunique())

print("\nTotal Sessions:")
print(events["Session_ID"].nunique())


# 4. EVENTS BY EVENT TYPE

print("\nEvents by Event Type:")
print(events["Event_Type"].value_counts())


# 5. EVENTS BY DEVICE

print("\nEvents by Device:")
print(events["Device"].value_counts())


# 6. EVENTS BY COUNTRY

print("\nEvents by Country:")
print(events["Country"].value_counts())


# 7. EVENTS BY ACQUISITION CHANNEL

print("\nEvents by Acquisition Channel:")
print(events["Acquisition_Channel"].value_counts())


# 8. FEATURE VIEWS

feature_views = events[
    events["Event_Type"] == "feature_view"
]

print("\nFeature Views:")
print(feature_views["Feature_Name"].value_counts())


# 9. FEATURE CLICKS

feature_clicks = events[
    events["Event_Type"] == "feature_click"
]

print("\nFeature Clicks:")
print(feature_clicks["Feature_Name"].value_counts())


# 10. CONVERT EVENT DATE

events["Event_Date"] = pd.to_datetime(
    events["Event_Date"]
)


# 11. CREATE MONTH COLUMN

events["Month"] = events["Event_Date"].dt.strftime("%Y-%m")


# 12. MONTHLY EVENTS

monthly_events = events.groupby("Month")["Event_ID"].count()

print("\nMonthly Events:")
print(monthly_events)


# 13. MONTHLY ACTIVE USERS

monthly_users = events.groupby("Month")["User_ID"].nunique()

print("\nMonthly Active Users:")
print(monthly_users)


# 14. MONTHLY SESSIONS

monthly_sessions = events.groupby("Month")["Session_ID"].nunique()

print("\nMonthly Sessions:")
print(monthly_sessions)


print("\nBASIC EDA COMPLETED")
