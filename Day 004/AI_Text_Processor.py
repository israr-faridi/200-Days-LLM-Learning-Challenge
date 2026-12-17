sentence=input("Enter Sentence: ")
replaceSentence=sentence.replace("JavaScript","Python")
print(f"Update Sentence: {replaceSentence}")
splitSentence=replaceSentence.split()
print(f"Words List: {splitSentence}")

print(f"Total Words: {len(splitSentence)}")