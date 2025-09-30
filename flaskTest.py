from flask import Flask, render_template
import random

sevens = open("newSevens.txt", "r")

#Pick a random word

wordIndex = random.randrange(1, 24010)

word = ""

for i in range(wordIndex):
    word = sevens.readline()

word = word[0:7]

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html", fuck = word)

app.run(host="0.0.0.0", port=80)

#python -m flask --app flaskTest.py run