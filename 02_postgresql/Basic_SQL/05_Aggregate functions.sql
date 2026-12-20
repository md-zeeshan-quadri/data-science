-- ====================================================================
-- 5. Aggregate Functions
-- ====================================================================
-- 1. Count all facilities.
-- Count non-NULL values.
SELECT COUNT(*) FROM cd.facilities;
-- Counts all rows in the facilities table.

-- 2. Find total membercost.
-- Calculate the total.
SELECT SUM(membercost) FROM cd.facilities;
-- Calculates the sum of membership costs.

-- 3. Find average membercost.
-- Calculate the average.
SELECT AVG(membercost) FROM cd.facilities;

-- 4. Find minimum membercost.
-- Finds the minimum value.
SELECT MIN(membercost) FROM cd.facilities;

-- 5. Find maximum membercost.
-- Finds the maximum value.
SELECT MAX(membercost) FROM cd.facilities;

-- Important interview concept: COUNT(*) vs COUNT(column)
SELECT COUNT(*) FROM cd.members;

-- Counts all rows
SELECT COUNT(recommendedby) FROM cd.members;
-- Counts only non-NULL values in recommendedby.

-- Use aliases to make the output readable:
SELECT COUNT(*) AS total_facilities, AVG(membercost) AS average_membercost, MAX(guestcost) AS heighest_guest_cost FROM cd.facilities;