
USE digital_product_analytics;

-- 1. Create User Conversion Stages

CREATE TEMPORARY TABLE user_conversion_stages AS

SELECT
    User_ID,

    MAX(CASE
        WHEN Event_Type = 'sign_up' THEN 1
        ELSE 0
    END) AS Sign_Up,

    MAX(CASE
        WHEN Event_Type = 'onboarding_complete' THEN 1
        ELSE 0
    END) AS Onboarding_Complete,

    MAX(CASE
        WHEN Event_Type IN ('feature_view', 'feature_click')
        THEN 1
        ELSE 0
    END) AS Feature_Usage,

    MAX(CASE
        WHEN Event_Type = 'subscription_view' THEN 1
        ELSE 0
    END) AS Subscription_View,

    MAX(CASE
        WHEN Event_Type = 'subscription_purchase' THEN 1
        ELSE 0
    END) AS Subscription_Purchase

FROM events
GROUP BY User_ID;


-- 2. Overall Conversion Stage Counts

SELECT
    COUNT(DISTINCT CASE
        WHEN Sign_Up = 1 THEN User_ID
    END) AS Signups,

    COUNT(DISTINCT CASE
        WHEN Onboarding_Complete = 1 THEN User_ID
    END) AS Onboarding_Completed,

    COUNT(DISTINCT CASE
        WHEN Feature_Usage = 1 THEN User_ID
    END) AS Feature_Users,

    COUNT(DISTINCT CASE
        WHEN Subscription_View = 1 THEN User_ID
    END) AS Subscription_Viewers,

    COUNT(DISTINCT CASE
        WHEN Subscription_Purchase = 1 THEN User_ID
    END) AS Purchasers

FROM user_conversion_stages;


-- 3. Sequential Conversion Funnel

CREATE TEMPORARY TABLE funnel_counts AS

SELECT
    1 AS Stage_Order,
    'Sign Up' AS Funnel_Stage,
    COUNT(*) AS Total_Users
FROM events
WHERE Event_Type = 'sign_up'

UNION ALL

SELECT
    2,
    'Onboarding Complete',
    COUNT(DISTINCT u.User_ID)
FROM user_conversion_stages u
WHERE u.Sign_Up = 1
AND u.Onboarding_Complete = 1

UNION ALL

SELECT
    3,
    'Feature Usage',
    COUNT(DISTINCT u.User_ID)
FROM user_conversion_stages u
WHERE u.Sign_Up = 1
AND u.Onboarding_Complete = 1
AND u.Feature_Usage = 1

UNION ALL

SELECT
    4,
    'Subscription View',
    COUNT(DISTINCT u.User_ID)
FROM user_conversion_stages u
WHERE u.Sign_Up = 1
AND u.Onboarding_Complete = 1
AND u.Feature_Usage = 1
AND u.Subscription_View = 1

UNION ALL

SELECT
    5,
    'Subscription Purchase',
    COUNT(DISTINCT u.User_ID)
FROM user_conversion_stages u
WHERE u.Sign_Up = 1
AND u.Onboarding_Complete = 1
AND u.Feature_Usage = 1
AND u.Subscription_View = 1
AND u.Subscription_Purchase = 1;


-- 4. Funnel Conversion Rate and Drop-Off

SELECT
    Funnel_Stage,
    Total_Users,

    ROUND(
        Total_Users /
        FIRST_VALUE(Total_Users) OVER (
            ORDER BY Stage_Order
        ) * 100,
        2
    ) AS Conversion_Percent,

    Total_Users - LAG(Total_Users) OVER (
        ORDER BY Stage_Order
    ) AS User_Change_From_Previous_Stage

FROM funnel_counts
ORDER BY Stage_Order;


-- 5. Overall Purchase Conversion Rate

SELECT
    COUNT(DISTINCT CASE
        WHEN Event_Type = 'sign_up'
        THEN User_ID
    END) AS Total_Signups,

    COUNT(DISTINCT CASE
        WHEN Event_Type = 'subscription_purchase'
        THEN User_ID
    END) AS Total_Purchasers,

    ROUND(
        COUNT(DISTINCT CASE
            WHEN Event_Type = 'subscription_purchase'
            THEN User_ID
        END) /
        COUNT(DISTINCT CASE
            WHEN Event_Type = 'sign_up'
            THEN User_ID
        END) * 100,
        2
    ) AS Overall_Purchase_Conversion_Percent

FROM events;


-- 6. Remove Temporary Tables

DROP TEMPORARY TABLE funnel_counts;
DROP TEMPORARY TABLE user_conversion_stages;
