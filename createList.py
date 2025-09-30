
fObj = open("SCRABBLE_WORDS.txt", "r")


sevens = open("newSevens.txt", "w")

word = fObj.readline()

while(word != ""):
    if(len(word)==8):
        sevens.write(word)
    word = fObj.readline()