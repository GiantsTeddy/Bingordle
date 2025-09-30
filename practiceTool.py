import random

#Pick a scrabble word

sevens = open("newSevens.txt", "r")

wordIndex = random.randrange(1, 24010)

word = ""

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
tableOfContents = [0, 1292, 2959, 5086, 6364, 7194, 8261, 9262, 10158, 10675, 10987, 11325, 12171, 13452, 13931, 14576, 16419, 16550, 17975, 20713, 22112, 22669, 23049, 23763, 23780, 23876]

for i in range(wordIndex):
    word = sevens.readline()

word = word[0:7]

#Put it into alphagram form

alphagram = sorted(list(word))

str = ""
for c in alphagram:
    str += c
    print(c)

print(str)


guess = input("What's the Guess?")
