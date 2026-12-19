marks = {
    "Python": 85,
    "Mathematics": 90,
    "Statistics": 78,
    "AI": 95
}
print("===== STUDENT MARKS REPORT =====\n")
for subject, score in marks.items():
    print(f"{subject}:{score}")

print(f"\nTotal Subjects: {len(marks)}")    

totalMarks=0
for  i in marks.values():
    totalMarks+=i
print(f"Total Obtained Marks: {totalMarks}")