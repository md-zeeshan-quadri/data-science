-- ================================
-- TOPIC: 01_SELECT
-- ================================

-----------------------------------------------------
-- Level 1 - Begineer (Q1 - Q5)		Basic SELECT
-----------------------------------------------------
-- CONCEPT 1: SELECT ALL COLUMNS
-- Question 1: Display all facilities.
SELECT * FROM cd.facilities;

-- CONCEPT 2: SELECT ALL COLUMNS
-- Question 2: Display all members
SELECT * FROM cd.members;

-- CONCEPT 3: SELECT ALL COLUMNS
-- Question 3: Display all bookings
SELECT * FROM cd.bookings;

-- CONCEPT 4: DISPLAY ONLY ONE COLUMN
-- Question 4: Display only name from the facilities table
SELECT name FROM cd.facilities;

-- CONCEPT 5: SELECT MULTIPLE COLUMNS
-- Question 5: Display first name,surname, telephone and joindate from the members table.
SELECT firstname, surname, telephone, joindate FROM cd.members;

--------------------------------------------------------------------------------------------------
-- Level 2 - Intermediate (Q6 - Q10)		Column selection and aliases
--------------------------------------------------------------------------------------------------
-- Question 6. Display facid and name from facilities.
SELECT facid, name FROM cd.facilities;

-- Question 7. Display memid, firstname and surname from members.
SELECT memid, firstname, surname FROM cd.members;

-- Question 8. Display bookid, facid and slots from bookings.
SELECT bookid, facid, slots FROM cd.bookings;

-- Question 9. Display the facility name but rename output column to facility_name using As.
SELECT name AS facility_name FROM cd.facilities;

-- name = Original column name in the database.
-- facility_name = Temporary name (alias)
-- AS = Gives a temporary name to the output column.

-- Question 10. Display firstname and surname, renaming them to first_name and last_name
SELECT firstname AS first_name, surname AS last_name FROM cd.members;
-- Remember: AS creates an output alias; it doesn't create a permanent database column.

---------------------------------------------------------------------------------------------------
-- LEVEL 3 - Advanced (Q11 - Q15)		DISTINCT and expressions
---------------------------------------------------------------------------------------------------
-- Q11. Display all unique facid values from bookings using DISTINCT.
SELECT DISTINCT facid FROM cd.bookings;

-- Understand:
-- SELECT tells PostgreSQL to retrieve data.
-- DISTINCT removes duplicate values.
-- facid is the column you want.

-- Q12. Display all unique memid values from bookings.
SELECT DISTINCT memid FROM cd.bookings;

-- Q13. Display all unique facility names from facilities.
SELECT DISTINCT name FROM cd.facilities;

-- Q14. Display membercost and guestcost, plus calculate the difference between them. Name the
--calculated column cost_difference.
SELECT membercost, guestcost, membercost - guestcost AS cost_difference FROM cd.facilities;

-- Q15. Display members' full names in a single column using string concatenation (||).
--Name the output full_name.
SELECT firstname ||' '|| surname AS full_name FROM cd.members;
-- || = joins two strings., ' ' = adds a space between the names.

--------------------------------------------------------------------------------------------------
-- Level 4 - Interview Practice (Q16 - Q20)		Independent problem-solving
--------------------------------------------------------------------------------------------------
-- Q16. Display facid, name, and calculate the difference between initialoutlay and
-- monthlymaintenance. Name it cost_difference.
SELECT facid, name, initialoutlay - monthlymaintenance AS cost_difference FROM cd.facilities;

-- Q17. Display bookid and starttime, and extract the booking year from starttime using EXTRACT.
SELECT bookid, starttime, EXTRACT(YEAR FROM starttime) AS booking_year FROM cd.bookings;

-- Q18. Display firstname, surname, and joindate from members with meaningful output column aliases.
SELECT firstname AS first_name, surname AS last_name, joindate AS joining_date FROM cd.members;

-- Q19. Display membercost,guestcost,and calculate theire sum.Name the calculated column combined_cost.
SELECT membercost, guestcost, membercost+guestcost AS combined_cost FROM cd.facilities;

-- Q20. Display the following information from the facilities table:
-- Facilily ID
-- Facility name
-- Member cost
-- Guest cost
-- Initial outlay
-- Monthly maintence
-- Give every output column a meaningful alias.
SELECT
	facid AS facilitities_id,
	name AS facility_name,
	membercost AS member_cost,
	guestcost AS guest_cost,
	initialoutlay AS initial_outlay,
	monthlymaintenance AS monthly_maintenance
FROM cd.facilities;