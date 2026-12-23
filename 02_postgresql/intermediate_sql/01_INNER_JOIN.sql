-- ======================================================== 
-- 01_INNER JOIN
-- ========================================================
-- Task 1: Members and their booking IDs
SELECT
	m.firstname,
	b.bookid
FROM cd.members AS m
INNER JOIN cd.bookings AS b
	ON m.memid = b.memid;

-- Task 2: Member names and booking slolts
SELECT
	m.firstname,
	m.surname,
	b.slots
FROM cd.members AS m
INNER JOIN cd.bookings AS b
	ON m.memid = b.memid;

-- Task 3: Facility names and booking IDs
SELECT
	f.name,
	b.bookid
FROM cd.facilities AS f
INNER JOIN cd.bookings AS b
	ON f.facid = b.facid;

-- Task 4: Member names, facility IDs and booking slots
SELECT
	m.firstname,
	m.surname,
	b.facid,
	b.slots
FROM cd.members AS m
INNER JOIN cd.bookings AS b
	ON m.memid = b.memid;

-- Task 5: All columns from members and bookings
SELECT
	m.*,
	b.*
FROM cd.members AS m
INNER JOIN cd.bookings AS b
	ON m.memid = b.memid;
--------------------------------------------------------------------------------------------------------------------------------------

-- These exercises will test whether you can independently solve Data Scientist and Data Analyst interview problems using PostgreSQL.

-- Task 1 - Customer Bookings Analysis
-- Business scenario: A spot club wants to identify which members have made bookings.

-- Write a query to display:
-- Member ID
-- First name
-- Surname
-- Bookings
-- Booking start time

SELECT
	m.memid,
	m.firstname,
	m.surname,
	b.bookid,
	b.starttime
FROM cd.members AS m
INNER JOIN cd.bookings AS b
	ON m.memid = b.memid;

-- Task 2 - facility Revenue Analysis
-- Business scenario: Management wants to analyze the facilities being booked and their associated costs.

-- Display:
-- Facility ID
-- Facility name
-- Member cost
-- Guest cost
-- Booking ID

SELECT
	f.facid,
	f.name,
	f.membercost,
	f.guestcost,
	b.bookid
FROM cd.facilities AS f
INNER JOIN cd.bookings AS b
	ON f.facid = b.facid;

-- Task 3 - Member Activity Analysis
-- Business scenario: Management wants to identify how many slots each member has booked.

-- Display:
-- Member ID
-- Firstname
-- Surname
-- Total booked slots

-- Requirememts:
-- Join members and bookings.
-- Use SUM() to calculate total booked slots.
-- Use GROUP BY

SELECT
	m.memid,
	m.firstname,
	m.surname,
	SUM(b.slots) AS total_booked_slots
FROM cd.members AS m
INNER JOIN cd.bookings AS b
	ON m.memid = b.memid
GROUP BY
	m.memid,
	m.firstname,
	m.surname;

-- Task 4: Three-Table
-- Business scenario: A sports club wants a complete booking report.
-- Display:
-- Member's first name
-- Member's surname
-- Facility name
-- Booking ID
-- Booking start time
-- Slots
SELECT
	m.firstname,
	m.surname,
	f.name,
	b.bookid,
	b.starttime,
	b.slots
FROM cd.members AS m
INNER JOIN cd.bookings AS b
	ON m.memid = b.memid
INNER JOIN cd.facilities AS f
	ON b.facid = f.facid;


-- Task 5 - Advanced Business Analysis

-- Business scenario: Management wants to identify which members have booked whick facilities and how many slots they booked.

-- Display:
-- Member's first name
-- Facility name
-- Total number of bookings
-- Total slots booked

-- Requirements:
-- Join all three tables.
-- Use COUNT() and SUM().
-- Use GROUP BY.
-- Sort results by total slots booked in descending order.

SELECT
	m.firstname,
	f.name AS facility_name,
	COUNT(b.bookid) AS booking_count,
	SUM(b.slots) AS total_slots
FROM cd.members AS m
INNER JOIN cd.bookings AS b
	ON m.memid = b.memid
INNER JOIN cd.facilities AS f
	ON b.facid = f.facid
GROUP BY
	m.memid,
	m.firstname,
	f.name
ORDER BY
	total_slots DESC;