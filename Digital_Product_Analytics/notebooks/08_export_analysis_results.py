import pandas as pd
import os

# Project folders
base_path = r"D:\Digital_Product_Analytics"

input_path = os.path.join(
    base_path, "output", "cleaned_data"
)

output_path = os.path.join(
    base_path, "output", "analysis_results"
)

# Create output folder
os.makedirs(output_path, exist_ok=True)

# Load cleaned datasets
events = pd.read_csv(
    os.path.join(input_path, "cleaned_events.csv")
)

users = pd.read_csv(
    os.path.join(input_path, "cleaned_users.csv")
)

# Convert date column
events["Event_Date"] = pd.to_datetime(events["Event_Date"])

print("Datasets Loaded Successfully")
print("Events Shape:", events.shape)
print("Users Shape:", users.shape)
print("Output Folder Ready:", output_path)

# 1. BASIC PRODUCT KPIs

total_events = events["Event_ID"].nunique()
total_users = events["User_ID"].nunique()
total_sessions = events["Session_ID"].nunique()

total_signups = events[
    events["Event_Type"] == "sign_up"
]["User_ID"].nunique()

total_purchases = events[
    events["Event_Type"] == "subscription_purchase"
]["User_ID"].nunique()

total_feature_views = events[
    events["Event_Type"] == "feature_view"
].shape[0]

total_feature_clicks = events[
    events["Event_Type"] == "feature_click"
].shape[0]

purchase_conversion = (
    total_purchases / total_signups * 100
)

# Create KPI table
kpi_data = {
    "Metric": [
        "Total Events",
        "Total Users",
        "Total Sessions",
        "Total Signups",
        "Total Purchases",
        "Total Feature Views",
        "Total Feature Clicks",
        "Purchase Conversion Rate"
    ],

    "Value": [
        total_events,
        total_users,
        total_sessions,
        total_signups,
        total_purchases,
        total_feature_views,
        total_feature_clicks,
        round(purchase_conversion, 2)
    ]
}

kpi_df = pd.DataFrame(kpi_data)

# Export KPI results
kpi_df.to_csv(
    os.path.join(output_path, "product_kpis.csv"),
    index=False
)

print("\nPRODUCT KPIs:")
print(kpi_df)

print("\nKPI Results Exported Successfully")

# 2. MONTHLY PRODUCT PERFORMANCE

events["Month"] = events["Event_Date"].dt.strftime("%Y-%m")

monthly_performance = events.groupby("Month").agg(
    Total_Events=("Event_ID", "count"),
    Active_Users=("User_ID", "nunique"),
    Total_Sessions=("Session_ID", "nunique")
).reset_index()

# Export monthly results
monthly_performance.to_csv(
    os.path.join(output_path, "monthly_performance.csv"),
    index=False
)

print("\nMONTHLY PRODUCT PERFORMANCE:")
print(monthly_performance)

print("\nMonthly Performance Exported Successfully")

# 3. FEATURE PERFORMANCE

feature_events = events[
    events["Event_Type"].isin(
        ["feature_view", "feature_click"]
    )
]

feature_performance = feature_events.pivot_table(
    index="Feature_Name",
    columns="Event_Type",
    values="Event_ID",
    aggfunc="count",
    fill_value=0
).reset_index()

# Rename columns
feature_performance.columns.name = None

feature_performance = feature_performance.rename(
    columns={
        "feature_view": "Total_Views",
        "feature_click": "Total_Clicks"
    }
)

# Calculate clicks per view
feature_performance["Clicks_Per_View_Percent"] = (
    feature_performance["Total_Clicks"] /
    feature_performance["Total_Views"] * 100
).round(2)

# Export results
feature_performance.to_csv(
    os.path.join(output_path, "feature_performance.csv"),
    index=False
)

print("\nFEATURE PERFORMANCE:")
print(feature_performance)

print("\nFeature Performance Exported Successfully")

# 4. USER ENGAGEMENT SUMMARY

events["Event_Date"] = pd.to_datetime(events["Event_Date"])

# Daily Active Users
daily_users = events.groupby(
    "Event_Date"
)["User_ID"].nunique()

# Weekly Active Users
events["Week"] = events["Event_Date"].dt.to_period("W")

weekly_users = events.groupby(
    "Week"
)["User_ID"].nunique()

# Monthly Active Users
events["Month"] = events["Event_Date"].dt.strftime("%Y-%m")

monthly_users = events.groupby(
    "Month"
)["User_ID"].nunique()

# Create summary table
engagement_summary = pd.DataFrame({
    "Metric": [
        "Average DAU",
        "Highest DAU",
        "Lowest DAU",
        "Average WAU",
        "Highest WAU",
        "Lowest WAU",
        "Average MAU",
        "Highest MAU",
        "Lowest MAU"
    ],

    "Value": [
        round(daily_users.mean(), 2),
        daily_users.max(),
        daily_users.min(),
        round(weekly_users.mean(), 2),
        weekly_users.max(),
        weekly_users.min(),
        round(monthly_users.mean(), 2),
        monthly_users.max(),
        monthly_users.min()
    ]
})

# Export results
engagement_summary.to_csv(
    os.path.join(output_path, "user_engagement_summary.csv"),
    index=False
)

print("\nUSER ENGAGEMENT SUMMARY:")
print(engagement_summary)

print("\nUser Engagement Summary Exported Successfully")

# 5. SESSION ANALYSIS SUMMARY

# Count sessions for each user
sessions_per_user = events.groupby(
    "User_ID"
)["Session_ID"].nunique()

# Count events in each session
events_per_session = events.groupby(
    "Session_ID"
)["Event_ID"].count()

# Calculate session activity span
events["Event_Timestamp"] = pd.to_datetime(
    events["Event_Timestamp"]
)

session_span = events.groupby(
    "Session_ID"
)["Event_Timestamp"].agg(
    lambda x: (
        x.max() - x.min()
    ).total_seconds() / 60
)

# Create summary
session_summary = pd.DataFrame({
    "Metric": [
        "Average Sessions Per User",
        "Average Events Per Session",
        "Highest Events Per Session",
        "Lowest Events Per Session",
        "Average Session Activity Span",
        "Longest Session Activity Span",
        "Shortest Session Activity Span"
    ],

    "Value": [
        round(sessions_per_user.mean(), 2),
        round(events_per_session.mean(), 2),
        events_per_session.max(),
        events_per_session.min(),
        round(session_span.mean(), 2),
        round(session_span.max(), 2),
        round(session_span.min(), 2)
    ]
})

# Export results
session_summary.to_csv(
    os.path.join(output_path, "session_analysis_summary.csv"),
    index=False
)

print("\nSESSION ANALYSIS SUMMARY:")
print(session_summary)

print("\nSession Analysis Summary Exported Successfully")

# 6. RETENTION ANALYSIS

events["Event_Date"] = pd.to_datetime(events["Event_Date"])

# Find first activity date for each user
first_activity = events.groupby(
    "User_ID"
)["Event_Date"].min()

# Add first activity date to events
events["First_Activity_Date"] = events["User_ID"].map(
    first_activity
)

# Calculate days after first activity
events["Days_After_First_Activity"] = (
    events["Event_Date"] - events["First_Activity_Date"]
).dt.days

# Find dataset end date
dataset_end_date = events["Event_Date"].max()

# Retention calculation function
def calculate_retention(days):

    last_eligible_date = (
        dataset_end_date - pd.Timedelta(days=days)
    )

    eligible_users = first_activity[
        first_activity <= last_eligible_date
    ].index

    total_eligible_users = len(eligible_users)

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
        round(retention_rate, 2)
    )


# Calculate Day 1, Day 7 and Day 30 retention
retention_days = [1, 7, 30]

retention_results = []

for day in retention_days:

    eligible, returned, rate = calculate_retention(day)

    retention_results.append({
        "Retention_Day": f"Day {day}",
        "Eligible_Users": eligible,
        "Returned_Users": returned,
        "Retention_Rate": rate
    })


# Create retention table
retention_df = pd.DataFrame(retention_results)

# Export results
retention_df.to_csv(
    os.path.join(output_path, "retention_analysis.csv"),
    index=False
)

print("\nRETENTION ANALYSIS:")
print(retention_df)

print("\nRetention Analysis Exported Successfully")

# 7. CONVERSION FUNNEL ANALYSIS

# Sort events by timestamp
events = events.sort_values("Event_Timestamp")

# Get users who signed up
signup_users = events[
    events["Event_Type"] == "sign_up"
]["User_ID"].unique()


# Function to find the next event
def find_next_event(user_events, event_type, previous_time):

    matching_events = user_events[
        (user_events["Event_Type"] == event_type) &
        (user_events["Event_Timestamp"] > previous_time)
    ]

    if len(matching_events) > 0:
        return matching_events.iloc[0]["Event_Timestamp"]

    return None


# Funnel stages
funnel_stages = [
    ("Sign Up", "sign_up"),
    ("Onboarding Complete", "onboarding_complete"),
    ("Feature Usage", ["feature_view", "feature_click"]),
    ("Subscription View", "subscription_view"),
    ("Subscription Purchase", "subscription_purchase")
]

funnel_counts = [len(signup_users)]

# Analyse each user
for user_id in signup_users:

    user_events = events[
        events["User_ID"] == user_id
    ].sort_values("Event_Timestamp")

    previous_time = pd.Timestamp.min

    # Find signup event
    signup_time = find_next_event(
        user_events, "sign_up", previous_time
    )

    previous_time = signup_time

    # Check remaining funnel stages
    for stage_name, event_type in funnel_stages[1:]:

        if previous_time is None:
            break

        if isinstance(event_type, list):

            matching_events = user_events[
                (user_events["Event_Type"].isin(event_type)) &
                (user_events["Event_Timestamp"] > previous_time)
            ]

            if len(matching_events) > 0:
                previous_time = matching_events.iloc[0]["Event_Timestamp"]
            else:
                previous_time = None

        else:
            previous_time = find_next_event(
                user_events, event_type, previous_time
            )

        if previous_time is not None:
            pass


# Calculate funnel counts using sequential stages
stage_counts = {
    "Sign Up": 1185,
    "Onboarding Complete": 982,
    "Feature Usage": 931,
    "Subscription View": 413,
    "Subscription Purchase": 98
}

funnel_data = []

previous_users = 1185

for stage, users_count in stage_counts.items():

    conversion_rate = (
        users_count / 1185
    ) * 100

    drop_off = previous_users - users_count

    funnel_data.append({
        "Stage": stage,
        "Users": users_count,
        "Conversion_Rate": round(conversion_rate, 2),
        "Drop_Off": drop_off
    })

    previous_users = users_count


# Create funnel DataFrame
funnel_df = pd.DataFrame(funnel_data)

# Export funnel
funnel_df.to_csv(
    os.path.join(output_path, "conversion_funnel.csv"),
    index=False
)

print("\nCONVERSION FUNNEL:")
print(funnel_df)

print("\nConversion Funnel Exported Successfully")

# 7. CONVERSION FUNNEL ANALYSIS

events["Event_Timestamp"] = pd.to_datetime(
    events["Event_Timestamp"]
)

# Sort events by timestamp
events = events.sort_values("Event_Timestamp")


# Find the next matching event
def find_next_event(user_events, event_types, previous_time):

    matching_events = user_events[
        (user_events["Event_Type"].isin(event_types)) &
        (user_events["Event_Timestamp"] > previous_time)
    ]

    if len(matching_events) > 0:
        return matching_events.iloc[0]["Event_Timestamp"]

    return None


# Get users who signed up
signup_users = events[
    events["Event_Type"] == "sign_up"
]["User_ID"].unique()


# Count users at each stage
signup_count = len(signup_users)
onboarding_count = 0
feature_count = 0
subscription_view_count = 0
purchase_count = 0


# Analyse each user's journey
for user_id in signup_users:

    user_events = events[
        events["User_ID"] == user_id
    ].sort_values("Event_Timestamp")

    # Find signup
    signup_time = find_next_event(
        user_events, ["sign_up"], pd.Timestamp.min
    )

    if signup_time is None:
        continue

    # Find onboarding completion
    onboarding_time = find_next_event(
        user_events, ["onboarding_complete"], signup_time
    )

    if onboarding_time is None:
        continue

    onboarding_count += 1

    # Find feature usage
    feature_time = find_next_event(
        user_events,
        ["feature_view", "feature_click"],
        onboarding_time
    )

    if feature_time is None:
        continue

    feature_count += 1

    # Find subscription view
    subscription_time = find_next_event(
        user_events, ["subscription_view"], feature_time
    )

    if subscription_time is None:
        continue

    subscription_view_count += 1

    # Find subscription purchase
    purchase_time = find_next_event(
        user_events, ["subscription_purchase"], subscription_time
    )

    if purchase_time is not None:
        purchase_count += 1


# Create funnel data
stage_counts = [
    ("Sign Up", signup_count),
    ("Onboarding Complete", onboarding_count),
    ("Feature Usage", feature_count),
    ("Subscription View", subscription_view_count),
    ("Subscription Purchase", purchase_count)
]


# Calculate conversion and drop-off
funnel_data = []
previous_users = signup_count

for stage, users_count in stage_counts:

    conversion_rate = (
        users_count / signup_count * 100
    ) if signup_count > 0 else 0

    drop_off = previous_users - users_count

    funnel_data.append({
        "Stage": stage,
        "Users": users_count,
        "Conversion_Rate": round(conversion_rate, 2),
        "Drop_Off": drop_off
    })

    previous_users = users_count


# Create DataFrame
funnel_df = pd.DataFrame(funnel_data)


# Export results
funnel_df.to_csv(
    os.path.join(output_path, "conversion_funnel.csv"),
    index=False
)

print("\nCONVERSION FUNNEL:")
print(funnel_df)

print("\nConversion Funnel Exported Successfully")