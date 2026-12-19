tasks = ["Assignment", "Quiz", "Presentation", "Project", "Revision"]
print(f"Original Tasks: {tasks}")
tasks.remove("Quiz")
tasks.pop(1)
tasks.pop()
print(f"Final Tasks: {tasks}")
print(f"Remaining Tasks: {len(tasks)}")