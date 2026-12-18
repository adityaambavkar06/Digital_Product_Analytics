
import pandas as pd
import numpy as np
import os

# STEP 1: SET FILE PATHS

events_path = r"D:\Digital_Product_Analytics\dataset\mobile_app_events.csv"
users_path = r"D:\Digital_Product_Analytics\dataset\mobile_app_users.csv"

# STEP 2: CHECK FILES

print("Events file exists:", os.path.exists(events_path))
print("Users file exists:", os.path.exists(users_path))

# STEP 3: LOAD DATASETS

events = pd.read_csv(events_path)
users = pd.read_csv(users_path)

print("\nDatasets Loaded Successfully")

# STEP 4: CHECK DATASET SIZE

print("\nEvents Dataset Shape:", events.shape)
print("Users Dataset Shape:", users.shape)

# STEP 5: VIEW FIRST FIVE ROWS

print("\nFirst 5 Rows of Events Dataset:")
print(events.head())

print("\nFirst 5 Rows of Users Dataset:")
print(users.head())

# STEP 6: CHECK COLUMN NAMES

print("\nEvents Dataset Columns:")
print(events.columns)

print("\nUsers Dataset Columns:")
print(users.columns)

# STEP 7: CHECK DATA TYPES

print("\nEvents Dataset Information:")
events.info()

print("\nUsers Dataset Information:")
users.info()

# STEP 8: CHECK MISSING VALUES

print("\nMissing Values in Events:")
print(events.isnull().sum())

print("\nMissing Values in Users:")
print(users.isnull().sum())

# STEP 9: CHECK DUPLICATES

print("\nDuplicate Rows in Events:")
print(events.duplicated().sum())

print("\nDuplicate Rows in Users:")
print(users.duplicated().sum())

# STEP 10: COUNT UNIQUE USERS AND SESSIONS

print("\nUnique Users:", events["User_ID"].nunique())

print("Unique Sessions:", events["Session_ID"].nunique())

# STEP 11: CHECK EVENT TYPES

print("\nDifferent Event Types:")
print(events["Event_Type"].unique())

# STEP 12: CHECK DEVICE TYPES

print("\nDevice Types:")
print(events["Device"].unique())

# STEP 13: CHECK SUBSCRIPTION PLANS

print("\nSubscription Plans:")
print(events["Subscription_Plan"].unique())

# STEP 14: CHECK DATE RANGE

events["Event_Timestamp"] = pd.to_datetime(events["Event_Timestamp"])

print("\nFirst Event Date:")
print(events["Event_Timestamp"].min())

print("\nLast Event Date:")
print(events["Event_Timestamp"].max())


# STEP 15: COUNT EACH EVENT TYPE

print("\nEvent Type Counts:")
print(events["Event_Type"].value_counts())

# STEP 16: CHECK MISSING FEATURE NAMES BY EVENT TYPE

print("\nMissing Feature Names by Event Type:")
print(events.groupby("Event_Type")["Feature_Name"].apply(
    lambda x: x.isnull().sum()
))

# STEP 17: CHECK SUBSCRIPTION PURCHASES

print("\nSubscription Purchase Events:")
purchases = events[events["Event_Type"] == "subscription_purchase"]

print(purchases[["User_ID", "Event_Timestamp", "Event_Value_USD"]].head())

print("\nTotal Purchase Events:", len(purchases))

print("Total Purchase Value:", purchases["Event_Value_USD"].sum())

# STEP 18: CHECK USERS WITH MISSING ACCOUNT DATES

print("\nUsers with Missing Account Creation Dates:")
print(users["Account_Created_At"].isnull().sum())

# STEP 19: CHECK WHETHER MISSING-DATE USERS HAVE ACTIVITY

missing_date_users = users[users["Account_Created_At"].isnull()]

active_missing_date_users = events[
    events["User_ID"].isin(missing_date_users["User_ID"])
]

print("Users with Missing Dates:", len(missing_date_users))

print("Events from Those Users:", len(active_missing_date_users))

# STEP 20: CHECK EVENT ID DUPLICATES

print("\nDuplicate Event IDs:")
print(events["Event_ID"].duplicated().sum())

# STEP 21: CHECK EVENT DATE FORMAT

print("\nEvent Date Data Type:")
print(events["Event_Timestamp"].dtype)
