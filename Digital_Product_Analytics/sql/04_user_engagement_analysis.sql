
USE digital_product_analytics;

-- 1. Daily Active Users (DAU)

SELECT
    Event_Date,
    COUNT(DISTINCT User_ID) AS Daily_Active_Users
FROM events
GROUP BY Event_Date
ORDER BY Event_Date;


-- 2. Weekly Active Users (WAU)

SELECT
    YEARWEEK(Event_Date, 3) AS Week,
    COUNT(DISTINCT User_ID) AS Weekly_Active_Users
FROM events
GROUP BY YEARWEEK(Event_Date, 3)
ORDER BY Week;


-- 3. Monthly Active Users (MAU)

SELECT
    DATE_FORMAT(Event_Date, '%Y-%m') AS Month,
    COUNT(DISTINCT User_ID) AS Monthly_Active_Users
FROM events
GROUP BY DATE_FORMAT(Event_Date, '%Y-%m')
ORDER BY Month;


-- 4. Average Daily Active Users

SELECT
    ROUND(AVG(Daily_Users), 2) AS Average_DAU
FROM (
    SELECT
        Event_Date,
        COUNT(DISTINCT User_ID) AS Daily_Users
    FROM events
    GROUP BY Event_Date
) AS Daily_Activity;


-- 5. Average Weekly Active Users

SELECT
    ROUND(AVG(Weekly_Users), 2) AS Average_WAU
FROM (
    SELECT
        YEARWEEK(Event_Date, 3) AS Week,
        COUNT(DISTINCT User_ID) AS Weekly_Users
    FROM events
    GROUP BY YEARWEEK(Event_Date, 3)
) AS Weekly_Activity;


-- 6. Average Monthly Active Users

SELECT
    ROUND(AVG(Monthly_Users), 2) AS Average_MAU
FROM (
    SELECT
        DATE_FORMAT(Event_Date, '%Y-%m') AS Month,
        COUNT(DISTINCT User_ID) AS Monthly_Users
    FROM events
    GROUP BY DATE_FORMAT(Event_Date, '%Y-%m')
) AS Monthly_Activity;
