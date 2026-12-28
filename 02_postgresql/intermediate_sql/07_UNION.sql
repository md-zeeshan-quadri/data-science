-- 1. Combine all "firstname" values from cd.members and all "name" values from cd.facilities using UNION.
SELECT firstname
FROM cd.members

UNION

SELECT name
FROM cd.facilities;

-- 2. Repeat Q1 using UNION ALL. Compare the number of rows.
SELECT firstname
FROM cd.members

UNION ALL

SELECT name
FROM cd.facilities;

-- 3. Combine member first names and facility names, but display unique values only.
SELECT firstname FROM cd.members
UNION
SELECT name FROM cd.facilities
ORDER BY firstname ASC;

-- 4. Combine member first names and facility names, retaining duplicates, and sort the final result alphabatically.
SELECT firstname FROM cd.members
UNION ALL
SELECT name FROM cd.facilities
ORDER BY firstname;

-- 5. Combine the following two datasets into one result:
-- 		Member first names from cd.members.
-- 		Facility names from cd.facilities.
-- Display two columns:
-- 		name
-- 		category(use'Member' or 'Facility' to identify the source).
SELECT
	firstname AS name,
	'Member' AS category
FROM cd.members

UNION ALL

SELECT
	name,
	'Facility'
FROM cd.facilities;