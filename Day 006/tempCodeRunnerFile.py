student = {
    "name": "Israr",
    "age": 22,
    "course": "Computer Science",
    "university": "BBSUL"
}

while True:
    print("\n===== STUDENT PROFILE MANAGER =====\n")
    print("1. View Profile")
    print("2. Update Profile")
    print("3. Add New Field")
    print("4. Remove Field")
    print("5. Total Fields")
    print("6. Exit\n")

    choice=int(input("Enter choice: "))
    if choice==1:
        for key,value in student.items():
            print(f"{key}: {value}")

    elif choice==2:
        fieldName=input("Enter field name: ")
        if fieldName in student:
            newValue=input("Enter new value: ")
            student[fieldName]=newValue
            print("Profile Updated Successfully!")
        else:
            print("This Value is not available.")
            
    elif choice==3:
        fieldName=input("Enter new field: ")
        if fieldName in student:
            print("This Field is Already Available!")
        else:
            newValue=input("Enter value: ")
            student[fieldName]=newValue
            print("Field Added Successfully!")
            
    elif choice==4:
        removeCity=input("Enter field to remove: ")
        if removeCity in student:
           student.pop(removeCity,"Not in profile")
           print("Field Removed Successfully!")
        else:
            print("Field Not Found!")
           
    elif choice==5:
        print(f"Total Fields: {len(student)}")

    elif choice==6:
        print("Goodbye!")
        break
    else:
        print("Invalid Choice! Please select 1 to 6.")
