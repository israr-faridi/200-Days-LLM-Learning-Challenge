courses={"Python","AI","Math","Python","English"}
print(f"Courses: {courses}")
courses.add("Java")
courses.remove("Math")
courses.discard("English")
print(f"Total Courses Length {len(courses)} and Unique Courses {courses}.")

print("\n=========== Set Operation ============ ")
A = {"Python", "AI", "Math"}
B = {"Python", "Java", "English"}

print("--------- A and B Union ---------")
print(A.union(B))
print("---------- A and B Intersection ---------")
print(A.intersection(B))
print("---------- A and B Difference ---------")
print(A.difference(B))