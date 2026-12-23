-- ==========================================================
-- 						02_WHERE
-- ==========================================================

-------------------------------------------------------------
-- Level 1 - Basic Filtering
-------------------------------------------------------------
-- Q1. Display all members whose memid is 5.
SELECT * FROM cd.members WHERE memid = 5;

-- Q2. Find all facilities whose membercost is greater than 0.
SELECT * FROM cd.facilities WHERE membercost > 0;

-- Q3. Find facilities where guestcost is less than 10.
SELECT * FROM cd.facilities WHERE guestcost < 10;

-- Q4. Display bookings where slots equals 2.
SELECT * FROM cd.bookings WHERE slots = 2;

-- Q5. Find members whose surname is 'Smith'.
SELECT * FROM cd.members WHERE surname = 'Smith';

--------------------------------------------------------
-- Level 2: Multiple conditions
--------------------------------------------------------
-- Q6. Find facilities where membercost is greather than 0 and guestcost is greater than 10.
SELECT * FROM cd.facilities WHERE membercost > 0 and guestcost > 10;

-- Q7. Find bookings where memid is 0 OR slots in 2.
SELECT * FROM cd.bookings WHERE memid = 0 OR slots = 2;

-- Q8. Find facilities where initialoutlay is greather than 1000 AND mothlymaintenance is less then 100.
SELECT * FROM cd.facilities WHERE initialoutlay > 1000 AND monthlymaintenance < 100;

-- Q9. Find members whose zipcode is greater than 10000 AND zipcode is less than 50000.
SELECT * FROM cd.members WHERE zipcode > 10000 AND zipcode < 50000

-- Q10. Find bookings where facid is 1 AND slots is greater than 2.
SELECT * FROM cd.bookings WHERE facid = 1 AND slots > 2;

-------------------------------------------------------
-- Level 3: Interview-style filtering
-------------------------------------------------------
-- Q11. Find facilities whose facid is either 1, 3, or 5 using IN.
SELECT * FROM cd.facilities WHERE facid IN(1, 3, 5);

-- Q12. Find facilities whose membercost is between 0 and 50.
SELECT * FROM cd.facilities WHERE membercost BETWEEN 0 AND 50;

-- Q13. Find members whose surname starts with the letter 'S' using LIKE.
SELECT
	surname
FROM cd.members
WHERE
	surname LIKE 'S%';

-- Q14. Find members whose recommendedby is NULL.
SELECT
	*
FROM cd.members
WHERE
	recommendedby IS NULL;

-- Q15. Find bookings after '2012-01-01' using starttime.
SELECT
	*
FROM cd.bookings
WHERE starttime > '2012-01-01';
--------------------------------------------------
-- THE END
--------------------------------------------------