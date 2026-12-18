
import pandas as pd
import os

# STEP 1: LOAD DATASETS

events = pd.read_csv(
    r"D:\Digital_Product_Analytics\dataset\mobile_app_events.csv"
)

users = pd.read_csv(
    r"D:\Digital_Product_Analytics\dataset\mobile_app_users.csv"
)

print("Datasets Loaded Successfully")

# STEP 2: CHECK ORIGINAL DATASET SIZE

print("\nOriginal Events Shape:", events.shape)
print("Original Users Shape:", users.shape)

# STEP 3: CONVERT DATE COLUMNS

events["Event_Timestamp"] = pd.to_datetime(
    events["Event_Timestamp"],
    errors="coerce"
)

events["Event_Date"] = pd.to_datetime(
    events["Event_Date"],
    errors="coerce"
)

users["Account_Created_At"] = pd.to_datetime(
    users["Account_Created_At"],
    errors="coerce"
)

print("\nDate Columns Converted")

# STEP 4: REMOVE DUPLICATE ROWS

events = events.drop_duplicates()
users = users.drop_duplicates()

# STEP 5: CHECK DUPLICATE IDS

print("\nDuplicate Event IDs:")
print(events["Event_ID"].duplicated().sum())

print("\nDuplicate User IDs:")
print(users["User_ID"].duplicated().sum())

# STEP 6: CHECK MISSING VALUES

print("\nMissing Values in Events:")
print(events.isnull().sum())

print("\nMissing Values in Users:")
print(users.isnull().sum())

# STEP 7: CHECK INVALID DATE VALUES

print("\nInvalid Event Timestamps:")
print(events["Event_Timestamp"].isnull().sum())

print("\nMissing Account Creation Dates:")
print(users["Account_Created_At"].isnull().sum())

# STEP 8: CHECK USER ID MATCHING

event_users = events["User_ID"].unique()

user_ids = users["User_ID"].unique()

missing_users = set(event_users) - set(user_ids)

print("\nUsers in Events but not in Users Dataset:")
print(len(missing_users))

# STEP 9: CREATE OUTPUT FOLDER

output_folder = r"D:\Digital_Product_Analytics\output\cleaned_data"

os.makedirs(output_folder, exist_ok=True)

# STEP 10: SAVE CLEANED DATASETS

events.to_csv(
    output_folder + r"\cleaned_events.csv",
    index=False
)

users.to_csv(
    output_folder + r"\cleaned_users.csv",
    index=False
)

print("\nCleaned Datasets Saved Successfully")

# STEP 11: CHECK FINAL DATASET SIZE

print("\nFinal Events Shape:", events.shape)
print("Final Users Shape:", users.shape)


# STEP 12: CHECK EVENT TYPES

print("\nEvent Types:")
print(events["Event_Type"].value_counts())

# STEP 13: CHECK NEGATIVE EVENT VALUES

print("\nNegative Event Values:")
print(events[events["Event_Value_USD"] < 0])

# STEP 14: CHECK DEVICE VALUES

print("\nDevice Values:")
print(events["Device"].value_counts())

# STEP 15: CHECK SUBSCRIPTION PLANS

print("\nSubscription Plans:")
print(events["Subscription_Plan"].value_counts())

# STEP 16: CHECK EMPTY USER IDs

print("\nEmpty User IDs:")
print((events["User_ID"] == "").sum())

# STEP 17: CHECK EMPTY SESSION IDs

print("\nEmpty Session IDs:")
print((events["Session_ID"] == "").sum())

# STEP 18: CHECK DATE ORDER

print("\nEvent Date and Timestamp Mismatch:")

print(
    (events["Event_Timestamp"].dt.strftime("%Y-%m-%d")
     != events["Event_Date"].dt.strftime("%Y-%m-%d")).sum()
)
