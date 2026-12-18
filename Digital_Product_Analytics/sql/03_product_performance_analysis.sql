
USE digital_product_analytics;

-- 1. OVERALL PRODUCT KPIs

SELECT
    COUNT(*) AS Total_Events,
    COUNT(DISTINCT User_ID) AS Total_Users,
    COUNT(DISTINCT Session_ID) AS Total_Sessions,
    SUM(CASE
        WHEN Event_Type = 'sign_up' THEN 1
        ELSE 0
    END) AS Total_Signups,
    COUNT(DISTINCT CASE
        WHEN Event_Type = 'subscription_purchase'
        THEN User_ID
    END) AS Total_Purchasers
FROM events;


-- 2. EVENT TYPE DISTRIBUTION

SELECT
    Event_Type,
    COUNT(*) AS Total_Events
FROM events
GROUP BY Event_Type
ORDER BY Total_Events DESC;


-- 3. MONTHLY PRODUCT ACTIVITY

SELECT
    DATE_FORMAT(Event_Date, '%Y-%m') AS Month,
    COUNT(*) AS Total_Events,
    COUNT(DISTINCT User_ID) AS Active_Users,
    COUNT(DISTINCT Session_ID) AS Total_Sessions
FROM events
GROUP BY DATE_FORMAT(Event_Date, '%Y-%m')
ORDER BY Month;

-- 4. FEATURE PERFORMANCE

SELECT
    Feature_Name,

    SUM(CASE
        WHEN Event_Type = 'feature_view' THEN 1
        ELSE 0
    END) AS Total_Views,

    SUM(CASE
        WHEN Event_Type = 'feature_click' THEN 1
        ELSE 0
    END) AS Total_Clicks,

    ROUND(
        SUM(CASE
            WHEN Event_Type = 'feature_click' THEN 1
            ELSE 0
        END) /
        NULLIF(
            SUM(CASE
                WHEN Event_Type = 'feature_view' THEN 1
                ELSE 0
            END), 0
        ) * 100,
        2
    ) AS Clicks_Per_View_Percent

FROM events
WHERE Event_Type IN ('feature_view', 'feature_click')
GROUP BY Feature_Name
ORDER BY Total_Views DESC;

-- 5. SUBSCRIPTION PURCHASE PERFORMANCE
SELECT
    Subscription_Plan,
    COUNT(*) AS Purchase_Events,
    COUNT(DISTINCT User_ID) AS Unique_Purchasers,
    ROUND(SUM(Event_Value_USD), 2)
        AS Recorded_Purchase_Value_USD
FROM events
WHERE Event_Type = 'subscription_purchase'
GROUP BY Subscription_Plan
ORDER BY Purchase_Events DESC;
