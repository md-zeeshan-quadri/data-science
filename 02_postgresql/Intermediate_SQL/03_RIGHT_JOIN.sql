-- ===================================================================
-- 03_RIGHT_JOIN
-- ===================================================================

-- 1. Business problem: Show all facilities, including facilities that have never received a booking(using RIGHT JOIN and LEFT JOIN).
SELECT
	f.facid,
	f.name,
	b.bookid,
	b.memid,
	b.starttime
FROM cd.bookings AS b
RIGHT JOIN cd.facilities AS f
	ON b.facid = f.facid
ORDER BY facid;

SELECT
	f.facid,
	f.name,
	b.bookid,
	b.memid,
	b.starttime
FROM cd.facilities AS f
LEFT JOIN cd.bookings AS b
	ON f.facid = b.facid
ORDER BY facid;

-- 2. Business problem: Find facilities that have never recieved and bookings.
SELECT
	f.facid,
	f.name,
	b.bookid,
	b.memid,
	b.starttime
FROM cd.bookings AS b
RIGHT JOIN cd.facilities AS f
	ON b.facid = f.facid
WHERE b.bookid IS NULL;

-- 1. Business problem: Display all facilities and their booking IDs.
-- RIGHT JOIN
SELECT
	f.facid,
	f.name,
	b.bookid
FROM cd.bookings AS b
RIGHT JOIN cd.facilities AS f
	ON b.facid = f.facid
ORDER BY facid;

-- LEFT JOIN
SELECT
	f.facid,
	f.name,
	b.memid,
	b.bookid
FROM cd.facilities AS f
LEFT JOIN cd.bookings AS b
	ON f.facid = b.facid
ORDER BY facid;

-- 2.Display all facilities and member IDs, including facilities without bookings.
SELECT
	f.facid,
	f.name,
	b.memid,
	b.bookid
FROM cd.bookings AS b
RIGHT JOIN cd.facilities AS f
	ON b.facid = f.facid;

-- 3. Find facilities that have never been booked.
SELECT
	f.facid,
	f.name,
	b.bookid,
	b.memid,
	b.starttime
FROM cd.bookings AS b
RIGHT JOIN cd.facilities AS f
	ON b.facid = f.facid
WHERE b.bookid IS NULL;

-- 4. Display all facilities with their bookings slots.
SELECT
	f.facid,
	f.name,
	b.slots
FROM cd.bookings AS b
RIGHT JOIN cd.facilities AS f
	ON b.facid = f.facid;

-- 5. Count bookings per facility
SELECT
	f.name AS facility_name,
	COUNT(b.bookid) AS total_bookings
FROM cd.facilities AS f
RIGHT JOIN cd.bookings AS b
	ON f.facid = b.facid
GROUP BY
	facility_name
ORDER BY
	total_bookings DESC;