import random

def game():
    score=random.randint(1,75)
    with open("Day 009/challenge_questions/highScorce.txt") as f:
            highScorce=f.read()

            if highScorce != "":
                highScorce=int(highScorce)
            else:
                highScorce=0
    print("Your Score",score)
    if(score>highScorce):
        with open("Day 009/challenge_questions/highScorce.txt","w") as f1:
            f1.write(str(score))
        print("This is your new High Score")

    return score
game()

