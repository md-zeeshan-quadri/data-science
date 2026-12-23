-- =====================================================================
-- 							DISTINCT
-- =====================================================================

--------------------------------------------------------------------
-- Level 1 – Basic DISTINCT
--------------------------------------------------------------------
-- Q1. Display all unique member costs from the facilities table.
SELECT DISTINCT membercost FROM cd.facilities;

-- Q2. Find all unique guest costs from the facilities table.
SELECT DISTINCT guestcost FROM cd.facilities;

-- Q3. Display all unique surnames from the members table.
SELECT DISTINCT surname FROM cd.members;

-------------------------------------------------------------
-- Level 2 – Multiple-column DISTINCT
-------------------------------------------------------------
-- Q4. Display unique combinations of membercost and guestcost.
SELECT DISTINCT membercost,guestcost FROM cd.facilities;

-- Q5. Display unique combinations of surname and firstname.
SELECT DISTINCT surname, firstname FROM cd.members;

-- Q6. Display unique combinations facid and memid from bookings.
SELECT DISTINCT facid, memid FROM cd.bookings;

---------------------------------------------------------------
-- Level 3 - Interview-style DISTINCT
---------------------------------------------------------------
-- Q7. Find unique facility IDs used in bookings.
SELECT DISTINCT facid FROM cd.bookings

-- Q8. Find unique members who had made bookings.
SELECT DISTINCT memid FROM cd.bookings;

-- Q9. Find unique booking dates from starttime.
SELECT DISTINCT starttime::date AS booking_date FROM cd.bookings;

-- Q10. Find unique combinations of facility ID and booking date.
SELECT DISTINCT facid, starttime::date AS booking_date FROM cd.bookings;