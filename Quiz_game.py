print("Welcome to my computer quiz!")

playing = input("Do you want to play? (YES/NO): ")
if playing.upper() != "YES":
    print("Okay, maybe next time!")
    quit()

print("Okay! Let's play :)")
score=0

answer = input("What does CPU stand for? ")
if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What is the brain of the computer? ")
if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
    
else:
    print("Incorrect!")

answer = input("Which memory is volatile? ")
if answer.lower() == "ram":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does WWW stand for? ")
if answer.lower() == "world wide web":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does ROM stand for? ")
if answer.lower() == "read only memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does ALU stand for? ")
if answer.lower() == "arithmetic logic unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does USB stand for? ")
if answer.lower() == "universal serial bus":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does OS stand for? ")
if answer.lower() == "operating system":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
print("You got "+str(score)+"question correct!")
print("you got "+str((score /8) *100)+"%")
