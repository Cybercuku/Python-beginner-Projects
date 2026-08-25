import random 
print(f"""
=============😇 WELCOME😇 ==================
HERE WHOEVER MAKE 5 SCORES FIRST WILL WIN!🎉
Choose : 🪨  ROCK, 📄  PAPER , ✂️  SCISSOR
============================================""")
randoo = 0
userr = 0
while True:
    if randoo == 5 or userr == 5:
        break
    user = input("enter your choice: ").lower().strip()
    choices = ["rock","paper","scissor"]
    rando = random.choice(choices)
    if user == "paper" and rando == "rock":
        userr += 1
        print(f"""
        COMPUTER RUNNING SCORE IS: {randoo}
        YOUR RUNNING SCORE IS: {userr}
        """)
    elif user == "paper" and rando == "scissor":
        randoo += 1
        print(f"""
        COMPUTER RUNNING SCORE IS: {randoo}
        YOUR RUNNING SCORE IS: {userr}
        """)
    elif user == "paper" and rando == "paper":
        print("DRAW 😬")
    elif user == "rock" and rando == "paper":
        randoo += 1
        print(f"""
        COMPUTER RUNNING SCORE IS: {randoo}
        YOUR RUNNING SCORE IS: {userr}
        """)
    elif user == "rock" and rando == "scissor":
        userr += 1
        print(f"""
        COMPUTER RUNNING SCORE IS: {randoo}
        YOUR RUNNING SCORE IS: {userr}
        """)
    elif user == "rock" and rando == "rock":
        print("DRAW 😬")
    elif user == "scissor" and rando == "rock":
        randoo += 1
        print(f"""
        COMPUTER RUNNING SCORE IS: 1 
        YOUR RUNNING SCORE IS: 0
        """)
    elif user == "scissor" and rando == "paper":
        userr += 1
        print(f"""
        COMPUTER RUNNING SCORE IS: {randoo} 
        YOUR RUNNING SCORE IS: {userr}
        """)
    elif user == "scissor" and rando == "scissor":
        print("DRAW 😬")
    else:
        print("WRITE AGAIN")

if randoo == 5:
    print(f"""
    COMPUTER WIN 🤖🎉
    """)
else:
    print(f"""
    YOU WIN 🎉😇
    """)

print(f"""
====================
      RESULTS
====================""")
print("COMPUTER SCORES🤖:",randoo)
print("YOU SCORES👀:",userr)

