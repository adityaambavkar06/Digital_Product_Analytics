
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


# 3. SORT EVENTS BY TIME

events = events.sort_values("Event_Timestamp")


# 4. CREATE FUNCTION TO FIND NEXT EVENT

def find_next_event(user_events, event_types, previous_time):

    matching_events = user_events[
        (user_events["Event_Type"].isin(event_types)) &
        (user_events["Event_Timestamp"] > previous_time)
    ]

    if matching_events.empty:
        return None

    return matching_events["Event_Timestamp"].min()


# 5. GET USERS WHO SIGNED UP

signup_users = events[
    events["Event_Type"] == "sign_up"
]["User_ID"].unique()

print("\nTotal Users Who Signed Up:")
print(len(signup_users))


# 6. CREATE FUNNEL COUNTERS

signup_count = 0
onboarding_count = 0
feature_usage_count = 0
subscription_view_count = 0
purchase_count = 0


# 7. CHECK EACH USER'S JOURNEY

for user_id in signup_users:

    user_events = events[
        events["User_ID"] == user_id
    ].sort_values("Event_Timestamp")

    # SIGN UP

    signup_time = find_next_event(
        user_events,
        ["sign_up"],
        pd.Timestamp.min
    )

    if signup_time is None:
        continue

    signup_count += 1


    # ONBOARDING COMPLETE

    onboarding_time = find_next_event(
        user_events,
        ["onboarding_complete"],
        signup_time
    )

    if onboarding_time is None:
        continue

    onboarding_count += 1


    # FEATURE USAGE

    feature_time = find_next_event(
        user_events,
        ["feature_view", "feature_click"],
        onboarding_time
    )

    if feature_time is None:
        continue

    feature_usage_count += 1


    # SUBSCRIPTION VIEW

    subscription_time = find_next_event(
        user_events,
        ["subscription_view"],
        feature_time
    )

    if subscription_time is None:
        continue

    subscription_view_count += 1


    # SUBSCRIPTION PURCHASE

    purchase_time = find_next_event(
        user_events,
        ["subscription_purchase"],
        subscription_time
    )

    if purchase_time is None:
        continue

    purchase_count += 1


# 8. CREATE FUNNEL SUMMARY

funnel_summary = pd.DataFrame({
    "Stage": [
        "Sign Up",
        "Onboarding Complete",
        "Feature Usage",
        "Subscription View",
        "Subscription Purchase"
    ],
    "Users": [
        signup_count,
        onboarding_count,
        feature_usage_count,
        subscription_view_count,
        purchase_count
    ]
})


# 9. CALCULATE CONVERSION RATE

funnel_summary["Conversion_Rate"] = (
    funnel_summary["Users"] / signup_count
) * 100


# 10. CALCULATE DROP-OFF

funnel_summary["Drop_Off"] = (
    funnel_summary["Users"].shift(1) -
    funnel_summary["Users"]
)

funnel_summary.loc[0, "Drop_Off"] = 0


print("\nCONVERSION FUNNEL")
print(funnel_summary.round(2))


# 11. CALCULATE OVERALL PURCHASE CONVERSION

if signup_count > 0:

    overall_conversion = (
        purchase_count / signup_count
    ) * 100

    print("\nOverall Purchase Conversion Rate:")
    print(round(overall_conversion, 2), "%")


print("\nCONVERSION ANALYSIS COMPLETED")
