s = open("sevens.txt", "r")

x = 0
i = 0
alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

indexes = []

word = s.readline()


while(i < 26):
    #print(alpha[i])
    #print(word[0])
    if alpha[i] == word[0]:
        indexes.append(x)
        i += 1

    x += 1
    word = s.readline()

print(indexes)
