-- 1. "Identify all facilities that charge guests more than 20 units per booking."

-- Simple
SELECT
	facid,
	name,
	guestcost
FROM cd.facilities
WHERE guestcost > 20;

-- Used CTEs
with expensive_facilities AS (
	SELECT
		facid,
		name,
		guestcost
	FROM cd.facilities
	WHERE guestcost > 20
)

SELECT *
FROM expensive_facilities;

-- 2. "Identify facilities charging guests more than 20, and then calculate the average guest cost of those facilities."

-- Simple
SELECT
	facid,
	name,
	AVG(guestcost) AS avg_guestcost
FROM cd.facilities
WHERE guestcost > 20
GROUP BY
	facid,
	name;
-- Used CTEs
WITH expensive_facilities AS (
	SELECT
		facid,
		name,
		guestcost
	FROM cd.facilities
)

SELECT
	facid,
	name,
	AVG(guestcost) AS avg_guestcost
FROM expensive_facilities
WHERE guestcost > 20
GROUP BY
	facid,
	name;

-- 3. Your manager wants to identify all facilities where the guest cost is greater than 15.

-- Simple
SELECT
	facid,
	name,
	guestcost
FROM cd.facilities
WHERE guestcost > 15;

-- Using CTEs
WITH expensive_facilities AS (
	SELECT
		facid,
		name,
		guestcost
	FROM cd.facilities
)
SELECT 
	facid,
	name,
	guestcost
FROM expensive_facilities
WHERE guestcost > 15;

-- 4. Facility Maintenance Analysis
-- Business scenario: A sports club manager wants to identify facilities that require high monthly maintenances.
-- Business requirement: Find all facilities whose monthly maintenance cost is greather than 100.
-- SIMPLE
SELECT
	facid,
	name,
	monthlymaintenance
FROM cd.facilities
WHERE monthlymaintenance > 100;

-- USING CTEs
WITH expensive_maintenance AS (
	SELECT
		facid,
		name,
		monthlymaintenance
	FROM cd.facilities
	WHERE monthlymaintenance > 100
)

SELECT *
FROM expensive_maintenance;

-- 5. Problem 5 - Expensive Facility Analysis
-- Business scenario: The management team wants to identify facilities that charge guests more than 25 units.
-- Business requirement: Find all facilities where guestcost is greather than 25.

-- Normal
SELECT
	facid,
	name,
	guestcost
FROM cd.facilities
WHERE guestcost > 25;

-- using CTEs
WITH expensive_facilities AS (
	SELECT
		facid,
		name,
		guestcost
	FROM cd.facilities
	WHERE guestcost > 25
)

SELECT * 
FROM expensive_facilities;

-- Problem 6 - Large Booking Analysis
-- Business scenario: A sports club wants to identify bookings where customers have reserved more than 2 slots.
-- Business requirement: Find all bookings where the number of slots is greather than 2.

-- Normal
SELECT
	bookid,
	facid,
	memid,
	slots
FROM cd.bookings
WHERE slots > 2;

-- using WITH
WITH higher_slots AS (
	SELECT
		bookid,
		facid,
		memid,
		slots
	FROM cd.bookings
	WHERE slots > 2
)

SELECT *
FROM higher_slots;

-- Problem 7 - Recently Joined Members
-- Business scenario: The membership department wants to identify members who joined the club after January 1, 2012.
-- Business requirement: Find all members whose joining date is after 2012-01-01.
SELECT
	memid,
	firstname,
	surname,
	joindate
FROM cd.members
WHERE joindate > (
	SELECT TO_TIMESTAMP(AVG(EXTRACT(EPOCH FROM joindate)))
	FROM cd.members
);

-- 8. Problem 8 - Facility Booking Performance
-- Business scenario: The management team wants to understand how many bookings each facility has received.
-- Business requirement: Calculate the total number of bookings for each facility.

-- normal
SELECT
	facid,
	COUNT(bookid) AS total_bookings
FROM cd.bookings
GROUP BY facid
ORDER BY facid;

-- using CTEs
WITH total_bookings AS (
	SELECT
		facid,
		COUNT(bookid) AS total_bookings
	FROM cd.bookings
	GROUP BY facid
)
SELECT *
FROM total_bookings
ORDER BY facid;

-- Problem 9 - Member Booking Activity
-- Business requirement: The sports club management wants to identify members who have made more than 20 bookings.
SELECT
	m.memid,
	m.firstname,
	m.surname,
	COUNT(b.bookid) AS total_bookings
FROM cd.members m
JOIN cd.bookings b
	ON m.memid = b.memid
GROUP BY
	m.memid,
	m.firstname,
	m.surname
HAVING COUNT(b.bookid) > 20
ORDER BY m.memid;
-----------------------------
WITH active_user AS (
	SELECT
		memid,
		COUNT(bookid) AS total_bookings
	FROM cd.bookings
	GROUP BY memid
	HAVING COUNT(bookid) > 20
)

SELECT
	m.memid,
	m.firstname,
	m.surname,
	a.total_bookings
FROM cd.members m
JOIN active_user a
	ON m.memid = a.memid
ORDER BY m.memid;