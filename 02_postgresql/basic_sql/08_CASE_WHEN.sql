-- ===================================================================================================================================
-- 08_CASE_WHEN
-- ===================================================================================================================================
-- Syntax:
-- SELECT
--     column_name,
--     CASE
--         WHEN condition1 THEN result1
--         WHEN condition2 THEN result2
--         ELSE default_result
--     END AS category
-- FROM table_name;

-- Remember these keywords:
-- CASE starts the conditional expression.
-- WHEN defines a condition.
-- THEN specifies the output.
-- ELSE specifies the default output.
-- END closes the expression.
-- AS gives the resulting column an alias.


-- Example 1: Categorize bookings based on slots.
SELECT
	bookid,
	slots,
	CASE
		WHEN slots > 3 THEN 'Large bookings'
		WHEN slots = 3 THEN 'Medium bookings'
		ELSE 'Small bookings'
	END AS booking_category
FROM cd.bookings;

-- Example 2: Categorize facilities based on membership cost.
SELECT
	name,
	membercost,
	CASE
		WHEN membercost = 0 THEN 'Free'
		WHEN membercost BETWEEN 1 AND 5 THEN 'Low Cost'
		WHEN membercost < 15 THEN 'Medium Cost'
		ELSE 'High Cost'
	END AS cost_category
FROM cd.facilities;
-- IMPORTANT: SQL checks the conditions from top to bottom. Once the condition is true, its result is returned.

-- Example 3: Categorize bookings and count them.
SELECT
	CASE
		WHEN slots > 3 THEN 'Large'
		WHEN slots > 1 THEN 'Medium'
		ELSE 'Small'
	END AS booking_category,
	COUNT(*) AS total_bookings
FROM cd.bookings
GROUP BY
	CASE
		WHEN slots > 3 THEN 'Large'
		WHEN slots > 1 THEN 'Medium'
		ELSE 'Small'
	END
ORDER BY total_bookings DESC;
-- This answers a business question:
-- "How many small, medium and large bookings do we have?"

-- Example 4: Count large and small bookings separately.
SELECT
    COUNT(*) AS total_bookings,

    SUM(
        CASE WHEN slots > 3 THEN 1 ELSE 0 END
    ) AS large_bookings,

    SUM(
        CASE WHEN slots <= 3 THEN 1 ELSE 0 END
    ) AS small_bookings

FROM cd.bookings;

-- Understand the logic:
-- If slots are greater than 3, return 1.
-- Otherwise, return 0.
-- SUM adds all the 1s and 0s.
-- This technique is called conditional aggregation.

-- It is frequently used in business analytics and Data Science SQL interviews.

-- Example 5: You can also use CASE WHEN inside filtering logic, although a direct WHERE condition is often simpler.
SELECT
	name,
	membercost,
	CASE
		WHEN membercost = 0 THEN 'Free'
		ELSE 'Paid'
	END AS membership_type
FROM cd.facilities
WHERE membercost >= 0;
--------------------------------------------------------------------------------------------------------------------------------------

-- Practical exercises
-- Q1. Categorize bookings as High if slots>4, Medium if slots>2, otherwise low.
SELECT
	CASE
		WHEN slots > 4 THEN 'High'
		WHEN slots > 2 THEN 'Medium'
		ELSE 'Low'
	END AS booking_category,
	COUNT(*) AS total_bookings
FROM cd.bookings
GROUP BY
	CASE
		WHEN slots > 4 THEN 'High'
		WHEN slots > 2 THEN 'Medium'
		ELSE 'Low'
	END
ORDER BY total_bookings DESC;

-- Q2. Categorize facilities as Free or Paid based on membercost.

SELECT
	CASE
		WHEN membercost = 0 THEN 'Free'
		ELSE 'Paid'
	END AS facility_category,
	COUNT(*) AS total_facilities
FROM cd.facilities
GROUP BY
	CASE
		WHEN membercost = 0 THEN 'Free'
		ELSE 'Paid'
	END
ORDER BY total_facilities DESC;

-- Q3. Count how many bookings are Large(slots>3) and how many are Small(slots<=3).
SELECT
	CASE
		WHEN slots > 3 THEN 'Large'
		ELSE 'Small'
	END AS booking_categories,
	COUNT(*) AS total_bookings
FROM cd.bookings
GROUP BY
	CASE
		WHEN slots > 3 THEN 'Large'
		ELSE 'Small'
	END
ORDER BY total_bookings DESC;

-- Q4. Categorize facilities by guestcost: Free(0), Cheap(below 25), Moderate(below 50), Expensive(otherwise).
SELECT
	name,
	guestcost,
	CASE
		WHEN guestcost = 0 THEN 'Free'
		WHEN guestcost < 25 THEN 'Cheap'
		WHEN guestcost < 50 THEN 'Moderate'
		ELSE 'Expensive'
	END AS facility_category
FROM cd.facilities;

-- Q5. Display each facility's name and membership category: No membership Fee if membercost = 0, otherwise Membership Required.
SELECT
	name,
	membercost,
	CASE
		WHEN membercost = 0 THEN 'No Membership Fee'
		ELSE 'Membership Required'
	END AS facility_category
FROM cd.facilities;
--------------------------------------------------------------------------------------------------------------------------------------