from random import choice

print "Welcome to the Glowrol Horror."
menu_while = 1
while menu_while == 1:
    menu = raw_input("Type in help to see the controls or play to start the game and press enter. (play, help)")
    if menu == "play" or menu == "0":
        menu_while = 0
    elif menu == "help" or menu == "1":
        print ""
        print "When there is a question with multiple answers you can answer by typing your choice or by its number (start counting from 0) and pressing enter. If there is an empty line with no question waiting for your respons pressing enter may help."
        print ""
    else:
        print "Error, wrong input!"

print ""

print "Game takes place at Glowrol Hill. A long time ago abandond city high in the mountains, isolated from civilization. Nearest town is 3 hours away by car and about 8 hours by foot."
print "You are an cuirios scientist willing to explore Glowrol Hill in search for an ancient artifact apparently lost there half of century ago."
print "You are driving by small mountain road with corner every few meters. What makes it even harder is rain witch had kept faling for past hour. Now the road is muddy and every corner is a death bait."
procced = raw_input("")
print "SUDDENLY you see a dark figure in the middle of the road."

dark_figure_while = 1
while dark_figure_while == 1:
    dark_figure = raw_input("What do you do? (break, stear, keep driving)")#dark_figure_value: 0-break, 1-stear, 2-keep driving
    if dark_figure == "break" or dark_figure == "0":
        dark_figure_value = 0
        dark_figure_while = 0
    elif dark_figure == "stear" or dark_figure == "1":
        dark_figure_value = 1
        dark_figure_while = 0
    elif dark_figure == "keep driving" or dark_figure == "2":
        dark_figure_value = 2
        dark_figure_while = 0
    else:
        print "Error, wrong input!"

print ""

if dark_figure_value == 0:
    print "Car starts to break with noisy sound, but mud makes it harder to stop. Before you could do anything else you hit the dark figure with front of the car. Figure bumps into the roof and rols onto the road behind."
    print "You look behind for a moment, but that appears to be fatal mistake as u chrash into the fense. Luckily you manadged to slow enough by breaking to not leap over the edge, but stop hanging half way down."
    procced = raw_input("")
    print "You alrady relifed at your seat, when car starts moving over the cliff!"

    cliff_while = 1
    while cliff_while == 1:
        cliff = raw_input("What do you do? ( exit( the car), drive backwards)")#cliff_value: 0-exit, 1-drive backwards
        if cliff == "exit" or cliff == "exit the car" or cliff == "exit( the car)" or cliff == "0":
            cliff_value = 0
            cliff_while = 0
        elif cliff == "drive backwards" or cliff == "1":
            cliff_value = 1
            cliff_while = 0
        else:
            print "Error, wrong input!"

    print ""
    
    if cliff_value == 1:
        print "You try to drive backwards, but the road is just to slippery so you only make things worse. Car keeps slipping until it falls down to the bottom of the mountain. Unfortunatly that is a 200 meter drop."
        print ""
        print "A month later a random traveller comes by and finds broken car and a body within it. Body is driven to the morgue and the case, after short investigaton, is sealed as an accident. The misteryios figure was not found during the investigaton, neither was the artifact you were searching for."
        procced = raw_input("")
        print "THE END"

    if cliff_value == 0:
        print "You open the door and carefully climb out of the car. As you touch the ground car slipps and falls over the edge. The fall would be fatal. You sit down on the road and try to get some breath"
        procced = raw_input("")
        print "You try to think of some options on what to do next."

        road_while = 1
        while road_while == 1:
            road = raw_input("What will you do? (check( the dark figure), travell( towards Glowrol Hill on foot))")#road_value: 0-check, 1-travell
            if road == "check" or road == "0":
                road_value = 0
                road_while = 0
            elif road == "travell" or road == "travel" or road == "1":
                road_value = 1
                road_while = 0
            else:
                print "Error, wrong input!"

            print ""

        if road_value == 0:
            print "You start to search for the figure, but it seems that it has disappeared. You could think that that was your imagination if there wouldnt be a blood stain on the road indicating the spot you hit the figure."
            print "Person who would live through that crash would be extrimly wounded and probably couldnt walk. So the question appers: was figure a human being or could it be somthing else?"
            road_value = 1
            procced = raw_input("")

        if road_value == 1:
            print "You continue the jurney on foot. Luckily most of it was already behind you so you shouldnt walk to long before you arrive at Glowrol Hill"
            procced = raw_input("")
            print "Road ahead seems endless and as that wouldnt be enough rain makes it extremly hard to walk. You are freezing"

            cold_while = 1
            while cold_while == 1:
                cold = raw_input("What do you do? (keep walking, find shalter)")#cold_value: 0-keep walking, 1-find shalter
                if cold == "keep walking" or cold == "0":
                    cold_value = 0
                    cold_while = 0
                elif cold == "find shalter" or cold == "1":
                    cold_value = 1
                    cold_while = 0
                else:
                    print "Error, wrong input!"

                print ""

            if cold_value == 0:
                print "You gathered your strength and travelled forth, but with that temperature you couldnt keep up. You cant feel your legs or arms, so you start looking around for shalter but there is no place to be seen."
                print "A few days later a car drove by the road and the driver noticed corpse lying by the road. He stepped out and called medic. He waited for them as instructed by their secretary and told them how he found the body."
                print "Just before driver entered the car he looked back for a second and he could swear he saw dark figure standing on the oppisite side of hill."
                if dark_figure_value == 0 or dark_figure_value == 1 :
                    print "Figure was just standing there and watching. But when the driver blinked it was gonne."
                if dark_figure_value == 2:
                    print "Figure was just standing there and the driver could hear a quiet laugh. But when he blinked it was gonne."
                procced = raw_input("") 
                print "THE END"

            if cold_value == 1:
                print "You start looking for shalter. When you already think that there is no shalters near by you notice a footstep in the mud a few meters of the road."
                procced = raw_input("")
                print "The footprints were recent, maybe a few hours ago, judging of the fact that mud was created when rain started to fall."

                footprints_while = 1
                while footprints_while == 1:
                    footprints = raw_input("Will you follow the footprints? (yes, no)")#footprints_value: 0-yes, 1-no
                    if footprints == "yes" or footprints == "0":
                        footprints_value = 0
                        footprints_while = 0
                    elif footprints == "no" or footprints == "1":
                        footprints_value = 1
                        footprints_while = 0
                    else:
                        print "Error, wrong input!"

                    print ""

                if footprints_value == 1:
                    print "You procced to travell by the road, but its to cold to keep up. You cant fell your legs or arms, but you still keep going. Road seems endless and your iron will starts to weaken. You fall on your knees and hope somebody passes by the road."
                    print "And somebody does. Well a few days too late."
                    procced = raw_input("")
                    print "THE END"

                if footprints_value == 0:
                    print "You folow the footprints along almost invisible forest path. Footprints seem a little bit too big to be human. Along the path you just cant get reed of the feeling somebody or something is watching you"
                    print "You think you hear very quiet almost unhearable cry coming from the woods. At first cry was intresting, but with time it has become iritating."
                    print "The lightning strikes and reveals nearby forest. For a moment you were able to see a little girl walking not much away from you."
                    procced = raw_input("")
                    print "There is something wrong with this girl."

                    girl_while = 1
                    while girl_while == 1:
                        girl = raw_input("What do you do? (shoult, follow her, continue( your way), run away)")#girl_value: 0-shoult, 1-follow her, 2-continue, 3-run away
                        if girl == "shoult" or girl == "shout" or girl == "0":
                            girl_value = 0
                            girl_while = 0
                        elif girl == "follow her" or girl == "follow" or girl == "1":
                            girl_value = 1
                            girl_while = 0
                        elif girl == "continue" or girl == "2":
                            girl_value = 2
                            girl_while = 0
                        elif girl == "run away" or girl == "run" or girl == "3":
                            girl_value = 3
                            girl_while = 0
                        else:
                            print "Error, wrong input!"

                    print ""

                    if girl_value == 0:
                        print "You call her by shoulting. She stops for a brief second and then keeps moving."
                        girl_while = 1
                        while girl_while == 1:
                            girl = raw_input("What do you do now? (follow her, continue( your way), run away)")
                            if girl == "follow her" or girl == "follow" or girl == "0":
                                girl_value = 1
                                girl_while = 0
                            elif girl == "continue" or girl == "1":
                                girl_value = 2
                                girl_while = 0
                            elif girl == "run away" or girl == "run" or girl == "2":
                                girl_value = 3
                                girl_while = 0
                            else:
                                print "Error, wrong input!"

                        print ""
                                
                    if girl_value == 3:
                        print "In panic you run away through the woods after a few minutes you get sure she is not following you."
                        print "*Achivment: coward*"
                        print "Soon after you relaze that you are lost in the woods. You try to find road or footprints but you are not sucsessfull."
                        print "Back in your hometown you are pronounsed missing, but you are never found. Your corpse has been food for hungry woolfs and the artifact was never found."
                        procced = raw_input("")
                        print "THE END"

                    if girl_value == 1:
                        print "You gather your curage and follow the girl step by step. You try not to be seen, but what makes it hard is silence around you."
                        print "The girl is moving slowly and her feet is baraly touching ground. She moves silently and the only sound she makes is a quiet cry."
                        print "When you already strat to think following is pointless and attemp to aproach her, she walks towards a dark cave almost invisible at this time of night."
                        print "By the cave there is a small stream of muddy water."
                        procced = raw_input("")
                        print "By entering the cave you might risk an encounter with girl."

                        cave_enterance_while = 1
                        while cave_enterance_while == 1:
                            cave_enterance = raw_input("What do you do? ( enter( the cave), river)")
                            if cave_enterance == "enter" or cave_enterance == "0":
                                cave_enterance_value = 0
                                cave_enterance_while = 0
                            elif cave_enterance == "river" or cave_enterance == "1":
                                cave_enterance_value = 1
                                cave_enterance_while = 0
                            else:
                                print "Error, wrong input!"

                        print ""
                                         
                

            

                
                
            
        
    


                            

procced = raw_input("")
