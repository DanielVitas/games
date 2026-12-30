from random import choice

x = [0,1]
while 1 == 1:
    times = raw_input("How many turns do you think you will last?")
    time = int(times)
    turns = 0
    loop = 1
                     
    print "Press enter " + str(time) + " times to win!"
    while loop == 1:
        if turns < time:
            procced = raw_input(str(time - turns))
            if choice(x) == 1:
                turns += 1
            else:
                loop = 0
        else:
            loop = 0
            print "You win"

    print "You lasted " + str(turns) + " /" + str(time) + "!"
    if turns < 1:
        print "You are VERY UNLUCKY" 
    elif turns < 2:
        print "You are UNLUCKY"
    elif turns < 3:
        print "You are AVERAGLY LUCKY"
    elif turns < 5:
        print "You are LUCKY"
    elif turns < 7:
        print "You are PRETY LUCKY"
    elif turns < 10:
        print "You are VERY LUCKY"
    elif turns < 12:
        print "You are EXTREMLY LUCKY"
    elif turn == 13:
        print "You couldn't be LESS LUCKY"
    elif turns < 15:
        print "You are ONE LUCKY MOTHERFUCKER"
    elif turns < 18:
        print "You are THE LUCKIEST MOTHERFUCKER ALIVE"
    elif turns < 21:
        print "Go into the CASINO, today is your LUCKY DAY"
    elif turns < 25:
        print "HOW THE FUCK DID YOU MANAGE TO DO THAT?!!"
    elif turns < 30:
        print "U HACKING BRO?"
    elif turns < 40:
        print "WTF IS THIS SHIT?"
    elif turns > 40:
        print "I GOT U! IK U RE HACKING. U CANT FOOL ME!"

    start = raw_input("")
    
