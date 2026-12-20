# Topics Covered:
# 1. Integer Set
# 2. String Set
# 3. Mixed Data Types
# 4. Duplicate Elements
# 5. Empty Set
# 6. Import Concept: Empty Set
# 7. Add
# 8. Update
# 9. Remove
# 10. Discart
# 11. Pop
# 12. Clear
# 13. Union
# 14. Intersection
# 15. Difference
# 16. Symmeteric Difference
# 17. issubset
# 18. issuperset
# 19. isdisjoint
# 20. copy
# 21. in
# 22. not in
# 23. Set iteration
# 24. Frozenset
# 25. Data Science Practical


# Creating Sets

# 1. Integer Set
numbers = {10, 20, 30, 40, 50}
print(numbers)

# 2. String Set
fruits = {"Apple", "Banana", "Orange"}
print(fruits)

# 3. Mixed Data Types
student = {"Zeeshan", 20, 95.5, True}
print(student)

# 4. Duplicate Elements
values = {10, 20, 10, 30, 20}
print(values)

# 5. Empty Set
empty_set = set()
print(empty_set)
print(type(empty_set))

# 6. Important concept: Empty Set
a = {}
print(type(a))

# Python mein {} empty dictionary banata hai, empty set nahi.
# Empty set banane ke liye set() use karna compulsory hai.

# 7. numbers = {10, 20, 30}

# This will raise TypeError:
# print(numbers[0])

# 8. Which elements can a Set contain?
# Set mein hashable objects store kiye ja sakte hain.

my_set = {10, 20, "Python", 3.5, True}
print(my_set)

# Lekin:
# This raises TypeError:
# my_set = {[10, 20], [30, 40]}

# Kyunki lists mutable aur unhashable hoti hain.

# Tuples ko Set mein rakh sakte hain, provided unke andar ke elements bhi hashable hon.
my_set = {(10, 20), (30, 40)}
print(my_set)

# 9. Data Science Application
customer_ids = [101, 102, 103, 101, 104, 102, 105]

unique_customers =  set(customer_ids)

print(unique_customers)

print("Total unique customers:", len(unique_customers))

# 10. add() - Add a single elements
numbers = {10, 20, 30}
numbers.add(40)
print(numbers)

# 11. Update() - Add multiple elements
numbers = {10, 20, 30}
numbers.update([40, 50, 60])
print(numbers)

# You can also pass other iterables:
numbers.update((70, 80))
numbers.update((90, 100))
print(numbers)

# 12. remove() - Remove an element
fruits = {"Apple", "Banana", "Orange"}
fruits.remove("Banana")
print(fruits)
# Important: Agar element exist nhi karta, remove() raises KeyError

# 13. discard() - Safe removal
fruits = {"Apple", "Banana", "Orange"}
fruits.discard("Mango")
print(fruits)

# 14. pop() - Remove a random/arbitrary element
numbers = {10, 20, 30, 40}
removed = numbers.pop()
print("Removed:", removed)
print("Remaining:", numbers)
# Set me pop kon sa element remove karega, ye predict nhi karna chahiye

# 15. clear() - Remove all elements
numbers = {10, 20, 30}
numbers.clear()
print(numbers)



# Set Operations

# 1. Union(|) -> Do sets ke saare unique elements ko combine karna.
A = {10, 20, 30}
B = {30, 40, 50}

print(A|B)

# 2. Intersection(&) -> Dono sets me common elements find karna.
print(A&B)

# 3. Difference(-) -> Ek set me present, doosre me absent elements.
print(A-B)
print(B-A)

# 4. Symmetric Difference(^) -> Dono sets ke unique elements, common elements ko exclude karke.
print(A^B)

# Note: Python sets unordered hote hain, isliye output me elements ka order different ho sakta hai



# Python Sets — Advanced Concepts

# Objective: Sets ke advanced concepts ko deeply understand karna, practical coding karna aur Data Science applications ke liye ready hona.

# 1. issubset() — Check subset

# Ek set ke saare elements doosre set mein present hain ya nahi, ye check karta hai.

A = {10, 20}
B = {10, 20, 30, 40}

print(A.issubset(B))
print(B.issubset(A))

# 2. issuperset() - Check superset

# Check karta hai ki ek set me dusre set ke saare elements present hain ya nhi.
A = {10, 20, 30, 40}
B = {10, 20}

print(A.issuperset(B))
print(B.issuperset(A))

# Remember:
# Subset: Smaller set checks bigger set.
# Superset: Bigger set checks smaller set.

# 3. isdisjoint() - Check common elements
# Check karta hai ki do sets me koi common elements hai ya nhi
# isdisjoint() ka matlab hai: Kya dono sets me ek bhi common elements nhi hai?

A = {10, 20, 30}
B = {40, 50, 60}
C = {20, 30, 40}

print(A.isdisjoint(B))
print(A.isdisjoint(C))

# True -> No common elements
# False -> At least one common element.]


# 4. copy() - Copy a set
# Ek set ki shallow copy create karta hai.

original = {10, 20, 30}

copied = original.copy()

copied.add(40)

print("Original:", original)
print("Copied:", copied)

# Important: Original set change nhi hua.

# 5. in and not in - Membership operators
# Check karte hain ki koi element set me present hai ya nhi.

# Membership Operators
fruits = {"Apple", "Banana", "Orange"}
print("Apple" in fruits)
print("Mango" in fruits)

print("Mango" not in fruits)
print("Apple" not in fruits)

# Data Science me duplicate IDs aur category membership check karne me useful hai.

# 6. Set Iteration using for loop
# Set ke elements ko individually access karne ke liye:

# Set Iteration

numbers = {10, 20, 30, 40, 50}

for number in numbers:
    print(number)

# Important:
# Set ka order guaranteed nhi hota.
# Indexing supported nhi hai.
# numbers[0] TypeError dega.

# 7. frozenset() - Immutable Set

# Normal set mutable hote hain, lekin frozenset immutable hota hai.

# Frozenset

numbers = frozenset([10, 20, 30, 40])

print(numbers)
print(type(numbers))

# Ye allowed hai:
print(numbers | {50, 60})
print(numbers & {20, 30, 50})

# Lekin ye allowed nhi:
#numbers.add(50)    # AttributerError
#numbers.remove(10)    # AttributerError


# 8. Data Science Practical Application

# Scenario: Do different marketing campaigns me customer aaye. Hamain unique customers aur common customers identify karne hain.

# Marketing Campaign Analysis

campaign_A = {101, 102, 103, 104, 105}
campaign_B = {103, 104, 105, 106, 107}

# Unique_Customers
all_customers = campaign_A | campaign_B
print("Total Unique:", len(all_customers))

# Customers in both campaigns
common_customers = campaign_A & campaign_B
print("Common Customers:", len(common_customers))

# Only campaign A
only_A = campaign_A - campaign_B
print("Only Campaign A:", len(only_A))

# Only campaign B
only_B = campaign_B - campaign_A
print("Only Campaign B:", len(only_B))

# Ye concepts customer segmentation, data cleaning aur duplicate detection me useful hain.