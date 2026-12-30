import random

again = 1

while again == 1:
        rps = ["rock", "paper", "scissors"]
        x = raw_input("Rock, paper or scissors?")
        y = random.choice(rps)
        print y

        if x == "rock" and y == "rock":
                print "Tie"

        elif x == "rock" and y == "paper":
                print "Defeat"

        elif x == "rock" and y == "scissors":
                print "Victory"

        elif x == "paper" and y == "rock":
                print "Victory"

        elif x == "paper" and y == "paper":
                print "Tie"

        elif x == "paper" and y == "scissors":
                print "Defeat"

        elif x == "scissors" and y == "rock":
                print "Defeat"

        elif x == "scissors" and y == "paper":
                print "Victory"

        elif x == "scissors" and y == "scissors":
                print "Tie"

        else :
                print "Error"


	
