
USE digital_product_analytics;

-- 1. Create First Activity Table

CREATE TEMPORARY TABLE user_first_activity (
    User_ID VARCHAR(20) PRIMARY KEY,
    First_Activity_Date DATE
);

INSERT INTO user_first_activity
SELECT
    User_ID,
    MIN(Event_Date)
FROM events
GROUP BY User_ID;


-- 2. Create Unique User Activity Dates Table

CREATE TEMPORARY TABLE user_activity_dates (
    User_ID VARCHAR(20),
    Event_Date DATE,
    PRIMARY KEY (User_ID, Event_Date)
);

INSERT INTO user_activity_dates
SELECT DISTINCT
    User_ID,
    Event_Date
FROM events;


-- 3. Day 1 Retention

SELECT
    COUNT(*) AS Eligible_Users,
    SUM(
        CASE WHEN a.User_ID IS NOT NULL
        THEN 1 ELSE 0 END
    ) AS Returned_Users,
    ROUND(
        SUM(
            CASE WHEN a.User_ID IS NOT NULL
            THEN 1 ELSE 0 END
        ) / COUNT(*) * 100,
        2
    ) AS Day_1_Retention_Percent
FROM user_first_activity u
LEFT JOIN user_activity_dates a
    ON u.User_ID = a.User_ID
    AND a.Event_Date = DATE_ADD(
        u.First_Activity_Date, INTERVAL 1 DAY
    )
WHERE DATE_ADD(u.First_Activity_Date, INTERVAL 1 DAY)
    <= (SELECT MAX(Event_Date) FROM events);


-- 4. Day 7 Retention

SELECT
    COUNT(*) AS Eligible_Users,
    SUM(
        CASE WHEN a.User_ID IS NOT NULL
        THEN 1 ELSE 0 END
    ) AS Returned_Users,
    ROUND(
        SUM(
            CASE WHEN a.User_ID IS NOT NULL
            THEN 1 ELSE 0 END
        ) / COUNT(*) * 100,
        2
    ) AS Day_7_Retention_Percent
FROM user_first_activity u
LEFT JOIN user_activity_dates a
    ON u.User_ID = a.User_ID
    AND a.Event_Date = DATE_ADD(
        u.First_Activity_Date, INTERVAL 7 DAY
    )
WHERE DATE_ADD(u.First_Activity_Date, INTERVAL 7 DAY)
    <= (SELECT MAX(Event_Date) FROM events);


-- 5. Day 30 Retention

SELECT
    COUNT(*) AS Eligible_Users,
    SUM(
        CASE WHEN a.User_ID IS NOT NULL
        THEN 1 ELSE 0 END
    ) AS Returned_Users,
    ROUND(
        SUM(
            CASE WHEN a.User_ID IS NOT NULL
            THEN 1 ELSE 0 END
        ) / COUNT(*) * 100,
        2
    ) AS Day_30_Retention_Percent
FROM user_first_activity u
LEFT JOIN user_activity_dates a
    ON u.User_ID = a.User_ID
    AND a.Event_Date = DATE_ADD(
        u.First_Activity_Date, INTERVAL 30 DAY
    )
WHERE DATE_ADD(u.First_Activity_Date, INTERVAL 30 DAY)
    <= (SELECT MAX(Event_Date) FROM events);


-- 6. Overall Retention Summary

SELECT
    COUNT(*) AS Total_Users,
    COUNT(DISTINCT User_ID) AS Users_With_Observed_Activity,
    MIN(First_Activity_Date) AS First_Activity,
    MAX(First_Activity_Date) AS Last_First_Activity
FROM user_first_activity;


-- 7. Remove Temporary Tables

DROP TEMPORARY TABLE user_activity_dates;
DROP TEMPORARY TABLE user_first_activity;
