
-- 1. CREATE PROJECT DATABASE

CREATE DATABASE digital_product_analytics;

USE digital_product_analytics;


-- 2. CREATE USERS TABLE

CREATE TABLE users (
    User_ID VARCHAR(20) PRIMARY KEY,
    Account_Created_At DATETIME,
    Device VARCHAR(50),
    Operating_System VARCHAR(50),
    Country VARCHAR(100),
    Acquisition_Channel VARCHAR(100),
    Subscription_Plan VARCHAR(50)
);


-- 3. CREATE EVENTS TABLE

CREATE TABLE events (
    Event_ID VARCHAR(20) PRIMARY KEY,
    User_ID VARCHAR(20),
    Session_ID VARCHAR(30),
    Event_Timestamp DATETIME,
    Event_Date DATE,
    Event_Type VARCHAR(50),
    Feature_Name VARCHAR(100),
    Device VARCHAR(50),
    Operating_System VARCHAR(50),
    Country VARCHAR(100),
    Acquisition_Channel VARCHAR(100),
    Event_Value_USD DECIMAL(10,2),
    Subscription_Plan VARCHAR(50)
);


-- 4. VERIFY TABLES

DESCRIBE users;

DESCRIBE events;

SHOW TABLES;

