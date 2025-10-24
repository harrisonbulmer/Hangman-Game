import random 

def welcome():
    print("""\n----------------Welcome-----------------
This is a Hangman game would you like to play?

1. Play
2. Exit
          """)
    while True:

        choice = input("Choice: ").strip()
        if choice == "1":
            print("Thank you for playing")
            game()
            break
        elif choice == "2":
            print("Goodbye!")
            exit()
        else:
            print("Invalid Input")
            continue


def game():
    

    hangman = ("""
------
|    |
|
|
|
|
|
|
|
------------
""",
"""
------
|    |
|    O
|
|
|
|
|
|
------------
""",
"""
------
|    |
|    O
|   -+-
|
|
|
|
|
------------
""",
"""
------
|    |
|    O
|  /-+-
|
|
|
|
|
------------
""",
"""
------
|    |
|    O
|  /-+-/
|
|
|
|
|
------------
""",
"""
------
|    |
|    O
|  /-+-/
|    |
|
|
|
|
------------
""",
"""
------
|    |
|    O
|  /-+-/
|    |
|    |
|   |
|   |
|
------------
""",
"""
------
|    |
|    O
|  /-+-/
|    |
|    |
|   | |
|   | |
|
------------
""")
    tryLeft = len(hangman) - 1;

    words = (
    "apple","bicycle","cloud","dolphin","emerald",
    "forest","guitar","horizon","island","jungle",
    "kite","lantern","mountain","nebula","ocean",
    "puzzle","quartz","river","sunset","tornado")

    word = random.choice(words).upper()
    guess = "-" * len(word)
    wrong = 0
    used = []

    print("\n Welcome to Hangman")

    while wrong < tryLeft and guess != word:
        print(hangman[wrong])
        print("The word is:\n", guess)
        letter = input("\nEnter your guess: ").upper()
        
        while letter in used:
            print("You have already guessed that letter")
            letter = input("Enter your guess: ").upper()
        used.append(letter)

        if letter in word:
            print(f"\n {letter} is in the word")

            new = ""
            for i in range(len(word)):
                if letter == word[i]:
                    new += letter
                else:
                    new += guess[i]
            guess = new
        else:
            print(f"\n'{letter}' isnt in the word")
            wrong += 1
    if wrong == tryLeft:
        print(hangman[wrong])
        print("You Failed")
    else:
        print(hangman[wrong])
        print("\nYou Guessed the word")
    
    print(f"\nThe word was {word}")
    again()

    
def again():
    print("""
Would you like to play again?
          
1. Play again
2. Exit""")
    choice = input("Choice: ")
    while True:
        if choice == "1":
            game()
        elif choice == "2":
            exit()
        else:
            print("Invalid input")
            continue



welcome()

