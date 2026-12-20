-- ===================================================================================================================================
-- 07 - HAVING
-- ===================================================================================================================================
-- Syntax:
-- SELECT column_name,
-- AGGREGATE_FUNCTION(column_name)
-- FROM table_name
-- GROUP BY column_name
-- HAVING
-- AGGREGATE_FUNCTION(column_name)
-- condition;
-----------------------------------------------------------
-- Example 1: WHERE
-- Find bookings where slots are greather than 3.
SELECT * 
FROM cd.bookings
WHERE slots > 3
ORDER BY slots ASC;
-- This filters individual booking records.

-- Example 2: HAVING
-- Find facilities having more than 400 bookings. or facilities with more than 400 bookings.
SELECT facid, COUNT(*) AS total_bookings FROM cd.bookings GROUP BY facid HAVING COUNT(*) > 400 ORDER BY total_bookings DESC;
-- This filters entire facility groups based on theire booking counts.
-- Interview tip: WHERE filters rows; HAVING filters groups.

-- Example 3: Members with more than 20 bookings.
SELECT memid, COUNT(*) as total_bookings FROM cd.bookings GROUP BY memid HAVING COUNT(*) > 20 ORDER BY total_bookings DESC;

-- Example 4: Facilities with total slots greather than 1000.
SELECT facid, SUM(slots) AS total_slots FROM cd.bookings GROUP BY facid HAVING SUM(slots) > 1000 ORDER BY total_slots;

-- Example 5: Facilities with average slots greather than 3.
SELECT facid, AVG(slots) AS average_slots FROM cd.bookings GROUP BY facid HAVING AVG(slots) > 3 ORDER BY average_slots DESC;

-- Example 6: Multiple conditions in HAVING
-- Find facilities with:
-- More than 300 bookings.
-- Total slots greather than 1000.
SELECT facid, COUNT(*) AS total_bookings, SUM(slots) AS total_slots FROM cd.bookings GROUP BY facid HAVING COUNT(*) > 300 and SUM(slots) > 1000 ORDER BY total_bookings DESC;
--------------------------------------------------------------------------------------------------------------------------------------

-- Interview-level concepts

-- 1. Can we use HAVING without GROUP BY?
-- Yes. In PostgreSQL, HAVING can be used with aggregate functions without an explicit GROUP BY.The entire filtered input is treated as one group.
SELECT COUNT(*) AS total_bookings FROM cd.bookings HAVING COUNT(*) > 1000;

-- 2. Can we use WHERE and HAVING together?
-- Yes!
SELECT facid, COUNT(*) AS total_bookings FROM cd.bookings WHERE facid > 3 GROUP BY facid HAVING COUNT(*) > 100 ORDER BY total_bookings DESC;

-- WHERE filters booking rows with facid > 3.
-- GROUP BY creates facility groups.
-- HAVING keeps groups with more than 100 qualifying bookings.

-- 3. Can we use COUNT(), SUM(), AVG() inside HAVING?
-- Yes. All three are commonly used
--------------------------------------------------------------------------------------------------------------------------------------

-- Your practical exercises

-- Q1. Find facilities having more than 500 bookings.
SELECT facid, COUNT(*) AS total_bookings FROM cd.bookings GROUP BY facid HAVING COUNT(*) > 500 ORDER BY total_bookings DESC;

-- Q2. Find members having more than 10 bookings.
SELECT memid, COUNT(*) AS total_bookings FROM cd.bookings GROUP BY memid HAVING COUNT(*) > 10 ORDER BY total_bookings DESC;

-- Q3. Find facilities whose total booking slots exceed 1200.
SELECT facid, SUM(slots) AS total_slots FROM cd.bookings GROUP BY facid HAVING SUM(slots) > 1200 ORDER BY total_slots DESC;

-- Q4. Find facilities whose average booking slots are less than 2.5.
SELECT facid, AVG(slots) AS average_slots FROM cd.bookings GROUP BY facid HAVING AVG(slots) < 2.5 ORDER BY average_slots DESC;

-- Q5. Find facilities having more than 300 bookings AND average slots greather than 2.5.
SELECT facid, COUNT(*) AS total_bookings, AVG(slots) AS average_slots FROM cd.bookings GROUP BY facid HAVING COUNT(*) > 300 AND AVG(slots) > 2.5 ORDER BY total_bookings DESC;
--------------------------------------------------------------------------------------------------------------------------------------

-- Interview challenge

-- Q1. Find the top 3 most active members based on booking count.
SELECT memid, COUNT(*) AS total_bookings
FROM cd.bookings
GROUP BY memid
HAVING COUNT(*) > 0
ORDER BY total_bookings DESC
LIMIT 3;

-- or 
SELECT memid, COUNT(*) AS total_bookings
FROM cd.bookings
GROUP BY memid
ORDER BY total_bookings DESC
LIMIT 3;

-- Q2. Find facilities whose total slots are greather than the overall average number of slots per booking.
SELECT facid, SUM(slots) AS total_slots FROM cd.bookings GROUP BY facid HAVING SUM(slots) > (SELECT AVG(slots) FROM cd.bookings);

-- Q3. Explain the difference between these two queries:
SELECT facid, COUNT(*) FROM cd.bookings WHERE slots > 2 GROUP BY facid;

SELECT facid, COUNT(*) FROM cd.bookings GROUP BY facid HAVING COUNT(*) > 2;
--------------------------------------------------------------------------------------------------------------------------------------
--------------------------------------------------------------------------------------------------------------------------------------