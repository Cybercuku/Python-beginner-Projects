import sys
import random
def main():
    name = input("What's your name? ").title()
    lives = 3
    keys = 0
    scores = 0
    completed_rooms = []
    print(f"""
        ================================================\n
        🎉 Welcome to Haunted game {name}😊
            U have total 3 lives ❤️ 
            Try escaping by solving riddles 
            Best of luck🍀\n
        Note:
            Write Enter if u want to start the game 
            and write exit if u want to exit the game!
        ===============================================""")
    print("U want to Enter / Exit the game?")
    user = input("").lower()
    if user == "enter":
        while lives > 0:
            print(f"""
            You stand in front of an old haunted house...
            There are two doors.

            1. 🩸 Red Door
            2. 🚪 Wooden Door
            3. 🏴 Black Door""")
            try:
                door = int(input("Which door u wannna choose? 1 or 2 or 3 "))
                if door == 1:
                    if "Red Room" in completed_rooms:
                        print("You have already completed this room!")
                    else:
                        result = riddle()
                        if result:
                            print("Correct 🎉\n You found a mysterious key! 🔑")
                            keys += 1
                            scores += 10
                            completed_rooms.append("Red Room")
                            completed_rooms.append("Red Room")
                            print("🔑 You found a key!")
                            print(f"🔑 Keys: {keys}/2")
                        
                        else:
                            lives -= 1
                            print(f"You lost a life 😔! Lives remaining: {lives} ❤️")
                
                elif door == 2:
                    if "Wooden Room" in completed_rooms:
                        print("You have already completed this room!")
                    else:
                        result = num_challenge()
                        if result:
                            print("Correct 🎉\n You found another mysterious key! 🔑")
                            keys += 1
                            scores += 10
                            completed_rooms.append("Wooden Room")
                            print("🔑 You found a key!")
                            print(f"🔑 Keys: {keys}/2")
                            
                        else:
                            lives -= 1
                            print(f"You lost one more life 😔! Lives remaining: {lives} ❤️")
                elif door == 3:
                    if keys < 2:
                        print("🔒 The Black Door is locked!")
                        print("You need both mysterious keys to open it. 🔑🔑")
                    else:
                        print("🖤 The Black Door slowly opens...")
                        result = ghost_battle()

                        if result:
                            print("🏃 You escaped the haunted house!")
                            scores += 20
                            print(f"⭐ Final Score: {scores}")
                            break
                        else:
                            lives -= 1
                            print(f"❤️ You lost a life! Lives remaining: {lives}")
                else:
                    print("That's not a valid door!")
                
            except ValueError:
                print("Inalid choice")
    elif user == "exit":
        print("Game exit")
    else:
        print("Invalid command")
    
def riddle():
    print(f"""You enter a dark room...
            A ghost appears! 👻

            The ghost says:

            "I have keys but open no locks.
            I have space but no room.
            What am I? """)
    answer = input("Answer? ").lower()
    if answer == "keyboard":
        return True
    else:
        return False
def num_challenge():
    print(f"""
    You enter a dark room...
            A ghost appears! 👻

            The ghost says:
    U have three trials.
    Guess the number between 1-10""")
    num = random.randint(1,10)
    trial = 3
    while trial > 0:
        guess = int(input("Guess? "))
        if guess == num:
            return True
        else:
            trial -= 1
    return False
def ghost_battle():
    player_hp = 30
    ghost_hp = 30

    print(f"""
    🖤 You enter the final room...

    👻 A powerful ghost appears!

    ⚔️ FINAL BATTLE ⚔️
    """)

    while player_hp > 0 and ghost_hp > 0:
        choices = ["attack","defend","run"]
        player = input("Enter your move? ").lower()
        if player not in choices:
            print("Invalid move!")
            continue
        ghost = random.choice(choices)
        print(f"👻 Ghost chose: {ghost}")
        if player == ghost:
            print("Draw!")

        elif (player == "attack" and ghost == "run") or \
            (player == "run" and ghost == "defend") or \
            (player == "defend" and ghost == "attack"):

            ghost_hp -= 10
        
          

        else:
            player_hp -= 10
            
        print(f"❤️ Your HP: {player_hp}")
        print(f"👻 Ghost HP: {ghost_hp}")

    if ghost_hp <= 0:
        print("🎉 You defeated the ghost!")
        return True

    else:
        print("💀 The ghost defeated you!")
        return False
            

if __name__ == "__main__":
    main()