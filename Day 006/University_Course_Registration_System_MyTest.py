print("\n===== COURSE REGISTRATION SYSTEM=====")
print("\n===== Student Info =====")
student=("Israr",22,"BBSUL")
name,age,university=student
print(f"Student: {name}")
print(f"Age: {age}")
print(f"University: {university}")


registerCourses={
    "Python":"3 Credit Hours",
    "Mathematics":"3 Credit Hours",
    "AI":"4 Credit Hours",
}
while True:
    
    print("\n ======= Menu =======")
    print("1. View Courses")
    print("2. Show Course Credit Hours")
    print("3. Add New Course")
    print("4. Update credit Hour")
    print("5. Remove Course")
    print("6. Exit\n")
    check=int(input("Enter choice: "))
    
    if check==1:
        print("\n====== Registered Courses ======")
        for key,value in registerCourses.items():
            print(f"{key}: {value}")
        print(f"\nTotal Registered Courses: {len(registerCourses)}")
        
    elif check==2:
        print("\n====== Check Credit Hours =====")
        checkCH=input("Enter Course Name: ").capitalize()
        print(f"{checkCH}: {registerCourses.get(checkCH,'Not Registered')}")

    elif check==3:
        print("\n====== Add New Course =====")
        addNewName=input("Add New Course Name: ").capitalize()
        if addNewName in registerCourses:
            print(f"{addNewName} Course is Already Register.")
        else:    
            addNewCH=input("Add New Course Credit Hours: ")+" Credit Hours"
            registerCourses[addNewName]=addNewCH
            print(f"{addNewName} Course Add Successfully!")
            
    elif check==4:
        print("\n====== Update Course Credit Hours =====")
        subjectName=input("Enter Course Name: ").capitalize()
        if subjectName in registerCourses:
            updateCH=input("Enter Credit Hours")+" Credit Hours"
            registerCourses[subjectName]=updateCH
            print(f"{subjectName} Course Update Successfully!")

        else:
            print(f"{subjectName} Course Is not available")
            
    elif check==5:
        print("\n====== Remove Course =====")
        removeCourse=input("Enter Course Name You Want to remove: ").capitalize()
        removed=registerCourses.pop(removeCourse,"Not Found")
        if removed=="Not Found":
            print(f"{removeCourse} Course is not Available")
        else:
            print(f"{removeCourse} Course is Successfully Removed!")

    elif check==6:
        print("Goodbye!")
        break
    else:
        print("Invalid Choice! Please select 1 to 6.")
