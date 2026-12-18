
-- 1. SELECT DATABASE

USE digital_product_analytics;


-- 2. VERIFY USER RECORDS

SELECT COUNT(*) FROM users;


-- 3. VERIFY EVENT RECORDS

SELECT COUNT(*) FROM events;


-- 4. VIEW SAMPLE USERS

SELECT * FROM users LIMIT 5;


-- 5. VIEW SAMPLE EVENTS

SELECT * FROM events LIMIT 5;


-- 6. VERIFY COLUMN STRUCTURE

DESCRIBE users;

DESCRIBE events;
