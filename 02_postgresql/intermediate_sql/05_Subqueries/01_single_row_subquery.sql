-- 1. Find all facilities whose member cost is greather than the average member cost of all facilities.
SELECT
	facid,
	name,
	membercost
FROM cd.facilities
WHERE membercost > (
	SELECT AVG(membercost)
	FROM cd.facilities
);
-- This technique is useful for identifying above-average prices, salaries, sales, expenses and other buesiness metrics.

-- 2. Find facilities whose monthly maintenance cost is greather than the average monthly maintenance cost.
SELECT
	facid,
	name,
	monthlymaintenance
FROM cd.facilities
WHERE monthlymaintenance > (
	SELECT AVG(monthlymaintenance)
	FROM cd.facilities
);

-- 3. Find facilities whose guestcost is greather than the average guest cost.
SELECT
	facid,
	name,
	guestcost
FROM cd.facilities
WHERE guestcost > (
	SELECT AVG(guestcost)
	FROM cd.facilities
);

-- 4. Find facilities whose initial outlay is greather than the average initialoutlay.
SELECT
	facid,
	name,
	initialoutlay
FROM cd.facilities
WHERE initialoutlay > (
	SELECT AVG(initialoutlay)
	FROM cd.facilities
);

-- 5. Find members whose joindate is later than the average joindate.
SELECT
	memid,
	firstname,
	surname,
	joindate
FROM cd.members
WHERE joindate > (
	SELECT TO_TIMESTAMP(AVG(EXTRACT(EPOCH FROM joindate)))
	FROM cd.members
);