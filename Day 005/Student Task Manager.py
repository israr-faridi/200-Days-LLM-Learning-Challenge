tasks=[]

while(True):
    print("\n===== STUDENT TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Total Tasks")
    print("5. Exit\n")
    
    choice=int(input("Enter your choice: "))
    if choice==1:
        addTask=input("Enter task: ")
        tasks.append(addTask)
        print("Task Added Successfully!")
    elif choice==2:
        print("===== YOUR TASKS =====")
        for i in range(len(tasks)):
            print(f"{i+1}. {tasks[i]}")
    elif choice==3:
        removeTask=int(input("Enter task number to remove: "))
        if removeTask >= 1 and removeTask <= len(tasks):
            tasks.pop(removeTask-1)
            print("Task Removed Successfully!")
        else:
            print("IndexError: pop index out of range")
    elif choice==4:
        print(f"Total Tasks: {len(tasks)}")
    elif choice==5:
        print("Goodbye!")
        break
    else:
        print("Invalid Choice! Please select 1 to 5.")
        
        