
import pandas as pd

base_path = r"D:\Digital_Product_Analytics\output\cleaned_data"

# Read original cleaned CSV files
users = pd.read_csv(base_path + r"\cleaned_users.csv")
events = pd.read_csv(base_path + r"\cleaned_events.csv")

print("USER DATASET")
print("Columns:", users.columns.tolist())
print(users.head(5).to_string(index=False))

print("\nEVENT DATASET")
print("Columns:", events.columns.tolist())
print(events.head(5).to_string(index=False))

print("\nUSER ID CHECK")
print("Missing User IDs:", users["User_ID"].isna().sum())

print("\nEVENT VALUE CHECK")
print(events["Event_Value_USD"].head(10).tolist())

