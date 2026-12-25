name="Abdul Qayyum"

with open("Day 009/challenge_questions/replaceText.txt","r") as f:
    data=f.read()
    newName=data.replace("Asim",name)
with open("Day 009/challenge_questions/replaceText.txt","w") as f:
    f.write(newName)
