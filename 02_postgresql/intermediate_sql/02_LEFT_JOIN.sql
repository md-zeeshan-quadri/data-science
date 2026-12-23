-- ================================================================================================
-- 02_LEFT_JOIN
-- ================================================================================================
-- Task 1: Display all members and theire bookings
SELECT
	m.memid,
	m.firstname,
	m.surname,
	b.bookid,
	b.facid,
	b.starttime,
	b.slots
FROM cd.members AS m
LEFT JOIN cd.bookings AS b
	ON m.memid = b.memid;

-- Task 2: Find members who have never booked any facility
SELECT
	m.memid,
	m.firstname,
	m.surname,
	address,
	telephone
FROM cd.members AS m
LEFT JOIN cd.bookings AS b
	ON m.memid = b.memid
WHERE b.bookid IS NULL;

-- Task 3: Display all facilities and their bookings
SELECT
	f.facid,
	f.name,
	b.bookid,
	b.memid,
	b.starttime,
	b.slots
FROM cd.facilities AS f
LEFT JOIN cd.bookings AS b
	ON f.facid = b.facid;

-- Task 4: Find facilities that have never been booked.
SELECT
	f.facid,
	f.name,
	b.bookid,
	b.slots
FROM cd.facilities AS f
LEFT JOIN cd.bookings AS b
	ON f.facid = b.facid
WHERE b.bookid IS NULL;

-- Task 5: Count bookings for every member, including members with zero bookings.
SELECT
	m.memid,
	m.firstname,
	m.surname,
	COUNT(b.bookid) AS total_bookings
FROM cd.members AS m
LEFT JOIN cd.bookings AS b
	ON m.memid = b.memid
GROUP BY
	m.memid,
	m.firstname,
	m.surname
ORDER BY m.memid;

-- Task 6: Calculate total_booked slots for every facility, including facilities with zero bookings.
SELECT
	f.facid,
	f.name,
	COALESCE(SUM(b.slots), 0) AS total_booked_slots
FROM cd.facilities AS f
LEFT JOIN cd.bookings AS b
	ON f.facid = b.facid
GROUP BY
	 f.facid,
	 f.name
ORDER BY total_booked_slots DESC;
--------------------------------------------------------------------------------------------------------------------------------------