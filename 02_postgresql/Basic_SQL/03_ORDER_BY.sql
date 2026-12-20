-- =====================================================
--					 SORT BY
-- =====================================================
--------------------------------------------------
-- Level 1: Basic sorting
--------------------------------------------------
-- Q1. Display all facilities sorted by membercost in ascending order.
SELECT * FROM cd.facilities ORDER BY membercost ASC;

-- Q2. Display all facilities sorted by guestcost in descending order.
SELECT * FROM cd.facilities ORDER BY guestcost DESC;

-- Q3. Display all members sorted by surname alphabatically.
SELECT * FROM cd.members ORDER BY surname;

-- Q4. Display all bookings sorted by starttime in ascending order.
SELECT * FROM cd.bookings ORDER BY starttime ASC;

-------------------------------------------------------
-- Level 2: Multiple-column sorting
-------------------------------------------------------
-- Q5. Sort facilities by membercost ascending and guestcost descending.
SELECT * FROM cd.facilities ORDER BY membercost ASC, guestcost DESC;

-- Q6. Sort members by surname ascending and first name ascending.
SELECT * FROM cd.members ORDER BY surname ASC, firstname ASC;
 
-- Q7. Sort bookings by memid ascending and starttime descending
SELECT * FROM cd.bookings ORDER BY memid ASC, starttime DESC;

---------------------------------------------------------
-- Level 3: Interview-style sorting
---------------------------------------------------------
-- Q8. Find facilities with membercost greather than 0 and sort them by membercost descending.
SELECT * FROM cd.facilities WHERE membercost > 0 ORDER BY membercost DESC;

-- Q9. Find bookings where slots is greater than 2 and sort them by starttime descending.
SELECT * FROM cd.bookings WHERE slots > 2 ORDER BY starttime DESC;

-- Q10. Find members whose surname starts with S and sort them alphabatically by surname.
SELECT * FROM cd.members WHERE surname LIKE 'S%' ORDER BY surname ASC;