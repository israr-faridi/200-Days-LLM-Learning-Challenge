def checkfinally():
    try:
        a=int(input("Enter A value:"))
        print(a)
        return
    except Exception as e:
        print(e)
        return
    finally:
        print("Hey I am Finally")
        
checkfinally()