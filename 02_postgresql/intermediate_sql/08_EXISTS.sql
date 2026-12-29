-- 1. Find members who have made atleast one bookings.
SELECT
	m.memid,
	m.firstname,
	m.surname
FROM cd.members AS m
WHERE EXISTS (
	SELECT 1
	FROM cd.bookings AS b
	WHERE b.memid = m.memid
);

-- 2. Members who have never made a booking(NOT EXISTS).
SELECT
	m.memid,
	m.firstname,
	m.surname
FROM cd.members AS m
WHERE NOT EXISTS(
	SELECT 1
	FROM cd.bookings AS b
	WHERE b.memid = m.memid
);

-- 3. Facilities that have received at least one booking.
SELECT
	f.facid,
	f.name
FROM cd.facilities AS f
WHERE EXISTS (
	SELECT 1
	FROM cd.bookings AS b
	WHERE f.facid = b.facid
);


-- 4. Members who have booked a particular facility.
SELECT
	m.memid,
	m.firstname,
	m.surname
FROM cd.members AS m
WHERE EXISTS (
	SELECT 1
	FROM cd.bookings AS b
	WHERE b.memid = m.memid
		AND b.facid = 0
);

-- b.facid = 0 -> Checks bookings for Tennis Court 1 only.