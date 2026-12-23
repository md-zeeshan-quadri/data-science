-- ====================================================================================================
-- 04.SELF_JOIN
-- ====================================================================================================
-- Business problem:

-- 1. Display each member's name alog with the name of member who recommende them.
SELECT
	m.firstname AS member_name,
	r.firstname AS recommender_name
FROM cd.members AS m
LEFT JOIN cd.members AS r
	ON m.recommendedby = r.memid;
	
-- 2. Find members who were not recommended by anyone.
SELECT
	m.firstname AS member_name,
	r.firstname AS recommender_name
FROM cd.members AS m
LEFT JOIN cd.members AS r
	ON m.recommendedby = r.memid
WHERE r.memid IS NULL;

-- Alternative approach
SELECT
	memid,
	firstname,
	surname
FROM cd.members
WHERE recommendedby IS NULL;
-------------------------------------------------------------