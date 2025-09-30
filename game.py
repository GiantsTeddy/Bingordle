
import random

sevens = open("newSevens.txt", "r")

#Pick a random word

wordIndex = random.randrange(1, 24010)

word = ""

for i in range(wordIndex):
    word = sevens.readline()

word = word[0:7]


#print(word)

#Put letter frequency into hashmap

letterMap = {}

for c in word:
    if letterMap.get(c) == None:
        letterMap[c] = 1
    else:
        letterMap[c] += 1

#print(letterMap)

#Play Game

win = False

for plays in range(8):
    tempMap = letterMap.copy()
    guess = input(f"Take a guess -- {8-plays} guesses left\n")
    while len(guess) != 7:
        guess = input(f"Take another guess -- {8-plays} guesses left\n")
    
    #Check for win
    if guess == word:
        win = True
        break
    
    printable = [""] * 7

    #Check greens
    for i in range(len(guess)):
        if word[i] == guess[i]:
            printable[i] = "G"
            tempMap[guess[i]] -= 1

    #check yellows
    for i in range(len(guess)):
        if word[i] != guess[i] and tempMap.get(guess[i]) != None and tempMap.get(guess[i]) > 0:
            printable[i] = "Y"
            tempMap[guess[i]] -= 1

    #Put grays
    for i in range(len(printable)):
        
        if printable[i] == "":
            printable[i] = "X"
    
    print(printable)

if win:
    print("Great Job! You WIN!")
else:
    print("Haha! You LOSE!")

print(word)

