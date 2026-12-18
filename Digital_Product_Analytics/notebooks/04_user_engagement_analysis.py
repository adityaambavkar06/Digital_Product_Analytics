
import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD CLEANED EVENTS DATA

events = pd.read_csv(
    r"D:\Digital_Product_Analytics\output\cleaned_data\cleaned_events.csv"
)

print("Events Dataset Loaded Successfully")


# 2. CONVERT EVENT DATE

events["Event_Date"] = pd.to_datetime(
    events["Event_Date"]
)


# 3. DAILY ACTIVE USERS (DAU)

daily_users = events.groupby("Event_Date")["User_ID"].nunique()

print("\nDaily Active Users:")
print(daily_users)

average_dau = daily_users.mean()

print("\nAverage Daily Active Users:")
print(round(average_dau, 2))

print("\nHighest Daily Active Users:")
print(daily_users.max())

print("\nLowest Daily Active Users:")
print(daily_users.min())


# 4. WEEKLY ACTIVE USERS (WAU)

events["Week"] = events["Event_Date"].dt.to_period("W")

weekly_users = events.groupby("Week")["User_ID"].nunique()

print("\nWeekly Active Users:")
print(weekly_users)

average_wau = weekly_users.mean()

print("\nAverage Weekly Active Users:")
print(round(average_wau, 2))

print("\nHighest Weekly Active Users:")
print(weekly_users.max())

print("\nLowest Weekly Active Users:")
print(weekly_users.min())


# 5. MONTHLY ACTIVE USERS (MAU)

events["Month"] = events["Event_Date"].dt.strftime("%Y-%m")

monthly_users = events.groupby("Month")["User_ID"].nunique()

print("\nMonthly Active Users:")
print(monthly_users)

average_mau = monthly_users.mean()

print("\nAverage Monthly Active Users:")
print(round(average_mau, 2))

print("\nHighest Monthly Active Users:")
print(monthly_users.max())

print("\nLowest Monthly Active Users:")
print(monthly_users.min())


# 6. MONTHLY EVENT ACTIVITY

monthly_events = events.groupby("Month")["Event_ID"].count()

print("\nMonthly Events:")
print(monthly_events)


# 7. MONTHLY ACTIVE USERS CHART

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_users.index,
    monthly_users.values,
    marker="o"
)

plt.title("Monthly Active Users")
plt.xlabel("Month")
plt.ylabel("Active Users")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# 8. DAILY ACTIVE USERS CHART

plt.figure(figsize=(10, 5))

plt.plot(
    daily_users.index,
    daily_users.values
)

plt.title("Daily Active Users")
plt.xlabel("Date")
plt.ylabel("Active Users")

plt.tight_layout()
plt.show()


# 9. WEEKLY ACTIVE USERS CHART

plt.figure(figsize=(10, 5))

plt.plot(
    weekly_users.index.astype(str),
    weekly_users.values,
    marker="o"
)

plt.title("Weekly Active Users")
plt.xlabel("Week")
plt.ylabel("Active Users")
plt.xticks(rotation=90)

plt.tight_layout()
plt.show()


print("\nUSER ENGAGEMENT ANALYSIS COMPLETED")
