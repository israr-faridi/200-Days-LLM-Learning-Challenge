secretNum=10
attemptCounter=0

while True:
    userNum=int(input("Guest correct number and win: "))
    
    attemptCounter+=1
    
    if userNum>secretNum:
        print(f"Guess a number: {userNum}\nToo High!")
    
    elif userNum<secretNum:
        print(f"Guess a number: {userNum}\nToo Low!")
    
    elif userNum==secretNum:
        print(f"Guess a number:  {userNum}\nCongratulations! You guessed it.!\nYou Guess {attemptCounter} attempts")
        break
