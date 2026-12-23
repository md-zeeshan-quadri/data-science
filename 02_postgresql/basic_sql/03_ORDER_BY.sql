-- 1. Display all facilities sorted by membercost in ascending order.
SELECT
	*
FROM
	cd.facilities
ORDER BY
	membercost ASC;

-- 2. Display all facilities sorted by guestcost in descending order.
SELECT
	*
FROM
	cd.facilities
ORDER BY
	guestcost DESC;

-- 3. Display all members sorted by surname alphabatically.
SELECT * FROM cd.members ORDER BY surname;

-- 4. Display all bookings sorted by starttime in ascending order.
SELECT * FROM cd.bookings ORDER BY starttime ASC;

-- 5. Sort facilities by membercost ascending and guestcost descending.
SELECT * FROM cd.facilities ORDER BY membercost ASC, guestcost DESC;

-- 6. Sort members by surname ascending and first name ascending.
SELECT * FROM cd.members ORDER BY surname ASC, firstname ASC;
 
-- 7. Sort bookings by memid ascending and starttime descending
SELECT * FROM cd.bookings ORDER BY memid ASC, starttime DESC;

-- 8. Find facilities with membercost greather than 0 and sort them by membercost descending.
SELECT * FROM cd.facilities WHERE membercost > 0 ORDER BY membercost DESC;

-- 9. Find bookings where slots is greater than 2 and sort them by starttime descending.
SELECT * FROM cd.bookings WHERE slots > 2 ORDER BY starttime DESC;

-- 10. Find members whose surname starts with S and sort them alphabatically by surname.
SELECT * FROM cd.members WHERE surname LIKE 'S%' ORDER BY surname ASC;