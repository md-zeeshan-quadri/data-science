-- ===========================================================
-- 					06. GROUP BY
-- ===========================================================

-- GROUP BY syntax
-- SELECT column_name, AGGREGATE_FUNCTIONS(column_name) FROM table_name GROUP BY column_name;

-- Example 1: Count bookings for each facility.
SELECT facid, COUNT(*) AS total_bookings FROM cd.bookings GROUP BY facid ORDER BY facid;

-- Example 2: Calculate total slots for each facility.
SELECT facid, SUM(slots) as total_slots FROM cd.bookings GROUP BY facid ORDER BY facid;

-- Example 3: Calculate average booking slots per facility
SELECT facid, AVG(slots) AS average_slots FROM cd.bookings GROUP BY facid ORDER BY facid;

-- Example 4: Count bookings for each member
SELECT memid, COUNT(*) AS total_bookings FROM cd.bookings GROUP BY memid ORDER BY total_bookings DESC;
-- This is a common business analytics problem: identifying the most active customers.

-- Example 5: Multiple-column GROUP BY
-- You can group by more than one column.
SELECT facid, memid, COUNT(*) AS total_bookings FROM cd.bookings GROUP BY facid, memid ORDER BY facid, memid;
-- This calculates bookings for each unique facility-member combination.

-- Important rule: If you select a regular column alongside aggregate functions, 
-- that column generally needs to appear in GROUP BY.
-- Incorrect
SELECT facid, memid, COUNT(*)
FROM cd.bookings
GROUP BY facid;
-- This fails because memid is neither grouped nor aggregated.