function obtainGuess(row){
    var str = ""
    for(var i = 0; i < 7; i++){
        str += document.getElementById("board").children[row].children[i].textContent
    }
    return str
}

function getLetterMap(word){
    var letterMap = {}

    for(var c of word){
        if(letterMap[c] == null){
            letterMap[c] = 1
        }
        else {
            letterMap[c] += 1
        }
    }
    return letterMap
}

function check(word, guess){
    tempMap = getLetterMap(word)
    //guess = input(f"Take a guess -- {8-plays} guesses left\n")
    if(guess.length != 7){ return }
    
    printable = new Array(7).fill("")

    //console.log(printable)

    //Check greens
    
    for(var i = 0; i < guess.length; i++){
        if(word[i] == guess[i]){
            printable[i] = "G"
            tempMap[guess[i]] -= 1
        }
    }

    //check yellows
    for(var i = 0; i < guess.length; i++){
        if(word[i] != guess[i] && tempMap[guess[i]] != null && tempMap[guess[i]] > 0){
            printable[i] = "Y"
            tempMap[guess[i]] -= 1
        }
    }

    //Put grays
    for(var i = 0; i < printable.length; i++){
        if(printable[i] == ""){
            printable[i] = "X"
        }
    }

    console.log(printable)
    return(printable);
}

function win(arr){
    for(var i = 0; i < arr.length; i++){
        if(arr[i] != "G"){
            return false;
        }
    }
    return true;
}

function takeTurn(guess, word){
    var p = check(guess, word)
    generateBox(document.getElementById("line" + turn), guess, p)
    turn++
}

var wholeAssShit = ""
var currTile = 0;
var currRow = 0;

//console.log("{{fuck}}")

document.addEventListener("keydown", function(e){
    console.log(e.key)
    var letter = e.key.toUpperCase();
    console.log(letter)
    if(letter == "BACKSPACE" && currTile > 0){
        currTile--
        document.getElementById("board").children[currRow].children[currTile].textContent = ""
    } else if(/^[a-zA-Z]+$/.test(letter) && letter.length == 1 && currTile < 7){
        document.getElementById("board").children[currRow].children[currTile].textContent = letter
        currTile++
    } else if(letter == "ENTER" && obtainGuess(currRow).length == 7){
        var arr = check(document.getElementById("game-container").dataset.word, obtainGuess(currRow))
        for(var i = 0; i < arr.length; i++){
            if(arr[i]=="G"){
                document.getElementById("board").children[currRow].children[i].style.backgroundColor = "#6ca965"
            } else if(arr[i]=="Y"){
                document.getElementById("board").children[currRow].children[i].style.backgroundColor = "#c8b653"
            } else {
                document.getElementById("board").children[currRow].children[i].style.backgroundColor = "#787c7f"
            }
        }

        currRow++
        currTile = 0;
    }
})