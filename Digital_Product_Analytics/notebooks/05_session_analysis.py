
import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD CLEANED EVENTS DATA

events = pd.read_csv(
    r"D:\Digital_Product_Analytics\output\cleaned_data\cleaned_events.csv"
)

print("Events Dataset Loaded Successfully")


# 2. CONVERT EVENT TIMESTAMP

events["Event_Timestamp"] = pd.to_datetime(
    events["Event_Timestamp"]
)


# 3. SESSIONS PER USER

user_sessions = events.groupby("User_ID")["Session_ID"].nunique()

print("\nSessions Per User - First 10 Users:")
print(user_sessions.head(10))

print("\nAverage Sessions Per User:")
print(round(user_sessions.mean(), 2))


# 4. EVENTS PER SESSION

session_events = events.groupby("Session_ID")["Event_ID"].count()

print("\nEvents Per Session - First 10 Sessions:")
print(session_events.head(10))

print("\nAverage Events Per Session:")
print(round(session_events.mean(), 2))

print("\nHighest Events in a Session:")
print(session_events.max())

print("\nLowest Events in a Session:")
print(session_events.min())


# 5. SESSION ACTIVITY GROUPS

session_activity = pd.cut(
    session_events,
    bins=[0, 3, 6, 9],
    labels=["1-3 Events", "4-6 Events", "7-9 Events"]
)

session_activity_count = session_activity.value_counts().sort_index()

print("\nSession Activity Groups:")
print(session_activity_count)


# 6. SESSION ACTIVITY PERCENTAGE

session_percentage = (
    session_activity_count / len(session_events)
) * 100

print("\nSession Activity Percentage:")
print(session_percentage.round(2))


# 7. SESSION ACTIVITY CHART

plt.figure(figsize=(8, 5))

session_activity_count.plot(kind="bar")

plt.title("Session Activity Groups")
plt.xlabel("Events Per Session")
plt.ylabel("Number of Sessions")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()


# 8. FIRST EVENT TIME OF EACH SESSION

session_start = events.groupby("Session_ID")[
    "Event_Timestamp"
].min()


# 9. LAST EVENT TIME OF EACH SESSION

session_end = events.groupby("Session_ID")[
    "Event_Timestamp"
].max()


# 10. CALCULATE SESSION ACTIVITY SPAN

session_duration = (
    session_end - session_start
).dt.total_seconds() / 60

print("\nSession Activity Span - First 10 Sessions:")
print(session_duration.head(10))


# 11. AVERAGE SESSION ACTIVITY SPAN

print("\nAverage Session Activity Span:")
print(round(session_duration.mean(), 2), "minutes")


# 12. LONGEST SESSION ACTIVITY SPAN

print("\nLongest Session Activity Span:")
print(round(session_duration.max(), 2), "minutes")


# 13. SHORTEST SESSION ACTIVITY SPAN

print("\nShortest Session Activity Span:")
print(round(session_duration.min(), 2), "minutes")


print("\nSESSION ANALYSIS COMPLETED")
