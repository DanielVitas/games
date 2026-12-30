from random import choice       

name = "name"
atype = "type"
effects = "effects"
power = "power"
accuracy = "accuracy"
pp = "pp"
possible_moves = "possible moves"
usable_pp = "usable pp"
level = "level"
hp = "hp"
atk = "atk"
adef = "def"
sp = "sp"
hppl = "hp per level"
atkpl = "atk per level"
defpl = "def per level"
sppl = "sp per level"
critical = "crit"
description = "description"

possible_gender = ["male","female"]
may = [0,0,1]
effective = 25
crit = 0
sharply = 0
much = ""
turn = 0

#VALUES-CHANGABLE *program runs no mater how you put those*
twister = {description:"Whips up a vicious twister to tear at the foe.",name:"TWISTER",atype:"DRAGON",effects:[""],power:40,accuracy:100,pp:20,usable_pp:20,critical:10}
scarry_face = {description:"Frightens with a scary face to sharply reduce SPEED.",name:"SCARRY FACE",atype:"NORMAL",effects:["sharply","lowers_speed"],power:0,accuracy:90,pp:10,usable_pp:10}
ancientpower = {description:"An attack that may raise all stats.",name:"ANCIENTPOWER",atype:"ROCK",effects:["may","raises_attack","raises_defence","raises_speed","raises_accuracy","raises_evasion","raises_crit"],power:60,accuracy:100,pp:20,usable_pp:20,critical:10}
dragon_dance = {description:"A mystical dance that ups ATTACK and SPEED.",name:"DRAGON DANCE",atype:"DRAGON",effects:["raises_attack", "raises_speed"],power:0,accuracy:10000000,pp:20,usable_pp:20}
mud_shot = {description:"Hurls mud at the foe and redces SPEED.",name:"MUD SHOT",atype:"GROUND",effects:["lowers_speed"],power:60,accuracy:95,pp:15,usable_pp:15,critical:10}
water_pulse = {description:"Attacks with ultrasonic waves. May cofuse the foe.",name:"WATER PULSE",atype:"WATER", effects:["may","confuse"], power:60, accuracy:100, pp:20,usable_pp:20,critical:10}
magnitude = {description:"A ground-shaking attack of random intensity.",name:"MAGNITUDE",atype:"GROUND",effects:[""],power:0,accuracy:100,pp:30,usable_pp:30,critical:10}
ember = {description:"A weak fire attack that may inflict burn.",name:"EMBER",atype:"FIRE",effects:["may","inflict_burn"],power:40,accuracy:100,pp:25,usable_pp:25,critical:10}
rock_slide = {description:"Large boulders are hurled. May cause flinching.",name:"ROCK SLIDE",atype:"ROCK",effects:["may","cause_flinching"],power:75,accuracy:95,pp:10,usable_pp:10,critical:10}
take_down = {description:"A reckless charge attack that also hurts the user.",name:"TAKE DOWN",atype:"NORMAL",effects:["recoil"],power:90,accuracy:85,pp:20,usable_pp:20,critical:10}
scratch = {description:"Scratches the foe with sharp claws.",name:"SCRATCH",atype:"NORMAL",effects:[""],power:40,accuracy:100,pp:35,usable_pp:35,critical:10}
water_gun = {description:"Squirts water to attack the foe.",name:"WATER GUN",atype:"WATER",effects:[""],power:40,accuracy:100,pp:25,usable_pp:25,critical:10}
mud_sport = {description:"Covers the user in mud to raise electrical resistance.",name:"MUD SPORT",atype:"GROUND",effects:["raises_electrical_resistance"],power:0,accuracy:100,pp:15,usable_pp:15,critical:10}
harden = {description:"Stiffens the body's muscles to raise DEFENSE.",name:"HARDEN",atype:"NORMAL",effects:["raises_defence"],power:0,accuracy:100000,pp:30,usable_pp:30}
bite = {description:"Bites with vicious fangs. May cause flinching.",name:"BITE",atype:"DARK",effects:["may","cause_flinching"],power:60,accuracy:100,pp:25,usable_pp:25,critical:10}
tackle = {description:"Charges the foe with a full-body tackle.",name:"TACKLE",atype:"NORMAL",effects:[""],power:35,accuracy:95,pp:35,usable_pp:35,critical:10}
sand_attack = {description:"Reduces the foe's accuracy by hurling sand in its face.",name:"SAND ATTACK",atype:"GROUND",effects:["lowers_accuracy"],power:0,accuracy:100,pp:15,usable_pp:15,critical:10}
howl = {description:"Howls to raise the spirit and boosts ATTACK.",name:"HOWL",atype:"NORMAL",effects:["raises_attack"],power:0,accuracy:10000000,pp:40,usable_pp:40}
sand_tomb = {description:"Throwes small rocks at foe 2 to 5 times.",name:"SAND TOMB",atype:"GROUND",effects:["hit_2-5_times"],power:15,accuracy:70,pp:15,usable_pp:15,critical:10}
focus_energy = {description:"Focuses energy to reise ATTACK and DEFENSE.",name:"FOCUS ENERGY",atype:"NORMAL",effects:["raises_attack","raises_defence"],power:0,accuracy:10000000,pp:30,usable_pp:30}
arm_thrust = {description:"Hits the foe with a hand 2 to 5 times.",name:"ARM THRUST",atype:"FIGHT",effects:["hit_2-5_times"],power:15,accuracy:100,pp:20,usable_pp:20,critical:10}
teleport = {description:"Teleports the user away from battle.",name:"TELEPORT",atype:"PSYCHIC",effects:["teleports_away"],power:0,accuracy:10000000,pp:25,usable_pp:25}
confusion = {description:"A week psychic attack that can confuse the foe.",name:"CONFUSION",atype:"PSYCHIC",effects:["may","confuse"],power:35,accuracy:100,pp:20,usable_pp:20,critical:10}
growl = {description:"Makes a loud noise that reduces foes ATTACK.",name:"GROWL",atype:"NORMAL",effects:["lowers_attack"],power:0,accuracy:100,pp:40,usable_pp:40}
double_team = {description:"Makes a copy of user and reises evasines.",name:"DOUBLE TEAM",atype:"NORMAL",effects:["raises_evasion"],power:0,accuracy:1000000,pp:15,usable_pp:15}
poison_sting = {description:"Sting that inflicts pain and poisons the foe.",name:"POISON STING",atype:"POISON",effects:["poison"],power:15,accuracy:100,pp:35,usable_pp:35,critical:10}
supersonic = {description:"Supersonic waves that confuse foe.",name:"SUPERSONIC",atype:"NORMAL",effects:["may","confuse"],power:0,accuracy:55,pp:20,usable_pp:20}
constrict = {description:"Contstricts a foe in vines to reduce its SPEED.",name:"CONSTRICT",atype:"NORMAL",effects:["lowers_speed"],power:10,accuracy:100,pp:35,usable_pp:35,critical:10}
acid = {description:"A skin melting acid that reduces armor.",name:"ACID",atype:"POISON",effects:["lowers_defence"],power:40,accuracy:100,pp:30,usable_pp:30,critical:10}

RAYQUAZA ={name:"RAYQUAZA",possible_moves:[ twister, scarry_face, ancientpower, dragon_dance],atype:"DRAGON",level:50,hp:42,atk:35,adef:4,sp:19,hppl:3,atkpl:3,defpl:2,sppl:2}
GROUDON = {name:"GROUDON",possible_moves:[ mud_shot, scarry_face, ancientpower],atype:"GROUND",level:50,hp:30,atk:7,adef:12,sp:64,hppl:3,atkpl:3,defpl:3,sppl:1}                     
KYGORE = {name:"KYGORE",possible_moves:[ water_pulse, scarry_face, ancientpower],atype:"WATER",level:50,hp:17,atk:9,adef:47,sp:9,hppl:3,atkpl:2,defpl:1,sppl:2}
CAMERUPT = {name:"CAMERUPT",possible_moves:[ magnitude, ember, rock_slide, take_down],atype:"FIRE",level:50,hp:10,atk:10,adef:6,sp:5,hppl:3,atkpl:2,defpl:2,sppl:1}
ANORITH = {name:"ANORITH",possible_moves:[ scratch, water_gun, mud_sport, harden],atype:"ROCK",level:50,hp:8,atk:3,adef:6,sp:4,hppl:3,atkpl:2,defpl:1,sppl:2}
POCHENA = {name:"POCHENA",possible_moves:[ bite, tackle, sand_attack, howl],atype:"DARK",level:50,hp:11,atk:12,adef:16,sp:16,hppl:2,atkpl:2,defpl:1,sppl:1}
TRAPINC = {name:"TRAPINC",possible_moves:[ bite, sand_tomb, sand_attack, scratch],atype:"GROUND",level:50,hp:10,atk:12,adef:15,sp:18,hppl:3,atkpl:2,defpl:1,sppl:2}
MAHIKUTA = {name:"MAHIKUTA",possible_moves:[ tackle, focus_energy, sand_attack, arm_thrust],atype:"FIGHT",level:50,hp:11,atk:10,adef:11,sp:14,hppl:4,atkpl:3,defpl:2,sppl:1}
RALTS = {name:"RALTS",possible_moves:[ teleport, confusion, growl, double_team],atype:"PSYCHIC",level:50,hp:12,atk:13,adef:15,sp:10,hppl:3,atkpl:1,defpl:3,sppl:2}
TENTACRUEL = {name:"TENTACRUEL",possible_moves:[ poison_sting, supersonic, constrict, acid],atype:"WATER",level:50,hp:10,atk:12,adef:11,sp:13,hppl:3,atkpl:2,defpl:2,sppl:2}


def hitpoints(pokemon):
    return pokemon[level]*pokemon[hppl] + pokemon[hp]

def attack(pokemon):
    return pokemon[level]*pokemon[atkpl] + pokemon[atk]

def defence(pokemon):
    return pokemon[level]*pokemon[defpl] + pokemon[adef]

def speed(pokemon):
    return pokemon[level]*pokemon[sppl] + pokemon[sp]

foe = RAYQUAZA
foe_false = foe
foe_attack = attack(foe)
foe_defence = defence(foe)
foe_speed = speed(foe)
foe_crit = 0
foe_attack1 = attack(foe)
foe_defence1 = defence(foe)
foe_speed1 = speed(foe)
foe_gender = choice(possible_gender)
my_pokemon = GROUDON
my_false_pokemon = my_pokemon
my_attack = attack(my_pokemon)
my_defence = defence(my_pokemon)
my_speed  = speed(my_pokemon)
my_attack1 = attack(my_pokemon)
my_defence1 = defence(my_pokemon)
my_speed1  = speed(my_pokemon)
my_crit = 0
my_gender = choice(possible_gender)
foe_crhp = hitpoints(foe)
foe_evasion = 100
foe_accuracy = 100
my_crhp = hitpoints(my_pokemon)
my_evasion = 100
my_accuracy = 100
turn = 1
hit_chance = []
crit_chance = []

def hit_fun():
    hit_chance = []
    hit_true = (current_move[accuracy] * my_accuracy * foe_evasion)/10000
    hit_false = 100 - hit_true
    hit_create = 0
    while hit_create < hit_true:
        hit_chance += [1]
        hit_create += 1
    hit_create = 0
    while hit_create < hit_false:
        hit_chance += [0]
        hit_create += 1

    if current_move[power] == 0:
        hit_true = current_move[accuracy]
        hit_false = 100 - hit_true
        hit_create = 0
        while hit_create < hit_true:
            hit_chance += [1]
            hit_create += 1
        hit_create = 0
        while hit_create < hit_false:
            hit_chance += [0]
            hit_create += 1

    hit = choice(hit_chance)
    if hit == 0:
        print my_pokemon[name] + "'s attack missed!"
    hit_chance = []

def crit_fun():
    crit = 0
    crit_chance = []
    if current_move[power] > 0 and hit == 1:
        crit_true = current_move[critical] + my_crit
        crit_false = 100 - crit_true
        crit_create = 0
        while crit_create < crit_true:
            crit_chance += [1]
            crit_create += 1
        crit_create = 0
        while crit_create < crit_false:
            crit_chance += [0]
            crit_create += 1

        crit = choice(crit_chance)
        if crit == 1:
            print "A critical hit!"
    crit_chance = []

def demage_fun():
    effective = types()
    if effective == 0:
        demage = (current_move[power]*my_attack/foe_defence)/2

    elif effective == 1:
        demage = (current_move[power]*my_attack/foe_defence)*2
                        
    elif effective == 2:
        demage = current_move[power]*my_attack/foe_defence

    if crit == 1:
            demage = int(demage * 2.5)
    print current_move[name] + " delt " + str(demage) + " demage!"

def speed_fun():
    if effect == "lowers_speed":
        foe_speed += -foe_speed1/5
        if sharply == 1:
            foe_speed += -foe_speed1/5
        if foe_speed < foe_speed1/2:
            foe_speed = foe_speed1/2
            print "Wild " + foe[name] + "'s speed can't go any lower!"
        else:    
            print "Wild " + foe[name] + "'s speed " + much + "fell!"

def my_turn():
    print my_pokemon[name] + " used " + current_move[name] + "!"
    hit_fun()
    crit_fun()
    demage_fun()
    if current_move[power] > 0 and hit == 1:
        demage_fun()

    if foe_crhp > 0 and my_crhp > 0:

        much = ""

        if current_move[effects][0] == "may":
            may_true = choice(may)
        else:
            may_true = 1

        if current_move[effects][0] == "sharply":
            sharplay = 1
            much = "sharply "

        if may_true == 1:
            for effect in current_move[effects]:

                if effect == "lowers_attack":
                    foe_attack += -foe_attack1/5
                    if sharply == 1:
                        foe_attack += -foe_attack1/5
                    if foe_attack < foe_attack1/2:
                        foe_attack = foe_attack1/2
                        print "Wild " + foe[name] + "'s attack can't go any lower!"
                    else:
                        print "Wild " + foe[name] + "'s attack " + much + "fell!"
                                    

                if effect == "lowers_defence":
                    foe_defence += -foe_defence1/5
                    if sharply == 1:
                        foe_defence += -foe_defence1/5
                    if foe_defence < foe_defence1/2:
                        foe_defence = foe_defence1/2
                        print "Wild " + foe[name] + "'s defense can't go any lower!"
                    else:
                        print "Wild " + foe[name] + "'s defence " + much + "fell!"

                speed_fun()


                if effect == "lowers_accuracy":
                    foe_accuracy += -30
                    if sharply == 1:
                        foe_accuracy += -30
                    if foe_accuracy < 20:
                        foe_accuracy = 20
                        print "Wild " + foe[name] + "'s accuracy can't go any lower!"
                    else:
                        print "Wild " + foe[name] + "'s accuracy " + much + "fell!"

                if effect == "lowers_evasion":
                    foe_evasion += 40
                    if sharply == 1:
                        foe_evasion += 40
                    if foe_evasion > 200:
                        foe_evasion = 200
                        print "Wild " + foe[name] + "'s evasion can't go any lower!"
                    else:
                        print "Wild " + foe[name] + "'s evasion " + much + "fell!"

                if effect == "raises_attack":
                    my_attack += my_attack1/5
                    if sharply == 1:
                        my_attack += my_attack1/5
                    if my_attack > my_attack1*2:
                        my_attack = my_attack1*2
                        print my_pokemon[name] + "'s attack can't go any higher!"
                    else:
                        print my_pokemon[name] + "'s attack " + much + "rose!"

                if effect == "raises_defence":
                    my_defence += my_defence1/5
                    if sharply == 1:
                        my_defence += my_defence1/5
                    if my_defence > my_defence1*2:
                        my_defence = my_defence1*2
                        print my_pokemon[name] + "'s defense can't go any higher!"
                    else:
                        print my_pokemon[name] + "'s defence " + much + "rose!"

                if effect == "raises_speed":
                    my_speed += my_speed1/5
                    if sharply == 1:
                        my_speed += my_speed1/5
                    if my_speed > my_speed1*2:
                        my_speed = my_speed1*2
                        print my_pokemon[name] + "'s speed can't go any higher!"
                    else:
                        print my_pokemon[name] + "'s speed " + much + "rose!"

                if effect == "raises_accuracy":
                    my_accuracy += 40
                    if sharply == 1:
                        my_accuracy += 40
                    if my_accuracy > 200:
                        my_accuracy = 200
                        print my_pokemon[name] + "'s accuracy can't go any higher!"
                    else:
                        print my_pokemon[name] + "'s accuracy " + much + "rose!"

                if effect == "raises_evasion":
                    my_evasion += -30
                    if sharply == 1:
                        my_evasion += -30
                    if my_evasion < 10:
                        my_evasion = 10
                        print my_pokemon[name] + "'s evasion can't go any higher!"
                    else:
                        print my_pokemon[name] + "'s evasion " + much + "rose!"

                if effect == "raises_crit":
                    my_crit += 20
                    if sharply == 1:
                        my_crit += 20
                    if my_crit > 90:
                        my_crit = 90
                        print my_pokemon[name] + "'s critical chance can't go any higher!"
                    else:
                        print my_pokemon[name] + "'s critical chance " + much + "rose!"

    print ""
    print foe[name] + " *" + foe_gender + "*     " + "Lv" + str(foe[level])
    print "     " + str(foe_crhp) + " /" + str(foe[hp]+foe[level]*foe[hppl]) + " HP"

    print ""
    print my_pokemon[name] + " *" + my_gender + "*     " + "Lv" + str(my_pokemon[level])
    print "     " + str(my_crhp) + " /" + str(my_pokemon[hp]+my_pokemon[level]*my_pokemon[hppl]) + " HP"

def types():
    if current_move[atype] == "DRAGON":
        if foe[atype] == "WATER" or foe[atype] == "DRAGON" or foe[atype] == "PSYCHIC":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "GROUND" or foe[atype] == "FIGHT":
            print "It's super effective!"
            return 1
        else:
            return 2

    elif current_move[atype] == "NORMAL":
        if foe[atype] == "ROCK" or foe[atype] == "GROUND":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "FIGHT":
            print "It's super effective!"
            return 1
        else:
            return 2

    elif current_move[atype] == "ROCK":
        if foe[atype] == "WATER" or foe[atype] == "GROUND":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "DRAGON" or foe[atype] == "FIGHT":
            print "It's super effective!"
            return 1
        else:
            print ""
            return 2

    elif current_move[atype] == "GROUND":
        if foe[atype] == "WATER" or foe[atype] == "DRAGON":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "GROUND" or foe[atype] == "FIRE":
            print "It's super effective!"
            return 1
        else:
            return 2

    elif current_move[atype] == "WATER":
        if foe[atype] == "WATER" or foe[atype] == "DRAGON":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "GROUND" or foe[atype] == "FIRE" or foe[atype] == "PSYCHIC":
            print "It's super effective!"
            return 1
        else:
            return 2

    elif current_move[atype] == "FIRE":
        if foe[atype] == "ROCK" or foe[atype] == "GROUND" or foe[atype] == "POISON":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "WATER" or foe[atype] == "DARK":
            print "It's super effective!"
            return 1
        else:
            return 2

    elif current_move[atype] == "DARK":
        if foe[atype] == "NORMAL" or foe[atype] == "DARK":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "PSYCHIC":
            print "It's super effective!"
            return 1
        else:
            return 2

    elif current_move[atype] == "FIGHT":
        if foe[atype] == "ROCK" or foe[atype] == "GROUND" or foe[atype] == "PSYCHIC":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "NORMAL" or foe[atype] == "ROCK" or foe[atype] == "GROUND":
            print "It's super effective!"
            return 1
        else:
            return 2

    elif current_move[atype] == "PSYCHIC":
        if foe[atype] == "ROCK" or foe[atype] == "GROUND" or foe[atype] == "DARK" or foe[atype] == "PSYCHIC":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "FIGHT" or foe[atype] == "POISON":
            print "It's super effective!"
            return 1
        else:
            return 2

    elif current_move[atype] == "POISON":
        if foe[atype] == "PSYCHIC" or foe[atype] == "POISON":
            print "It's not wery effective..."
            return 0
        elif foe[atype] == "FIGHT":
            print "It's super effective!"
            return 1
        else:
            return 2

def my_input(s):
    value = raw_input(s)
    return value.upper()

def main():
    global foe, foe_crhp, my_crhp, my_speed, foe_speed, my_accuracy

    name_while = 1
    while name_while == 1:
        my_name = my_input("Whats your name?")
        name_true = my_input ("So your name is " + my_name + "?")
        if name_true in ['YES', 'YEP', 'Y', '']:
            name_while = 0

    print "Wild " + foe[name] + " appeared!"
    print "Go! " + my_pokemon[name] + "!"

    print ""
    print foe[name] + " *" + foe_gender + "*     " + "Lv" + str(foe[level])
    print "     " + str(foe_crhp) + " /" + str(hitpoints(foe)) + " HP"

    print ""
    print my_pokemon[name] + " *" + my_gender + "*     " + "Lv" + str(my_pokemon[level])
    print "     " + str(my_crhp) + " /" + str(hitpoints(my_pokemon)) + " HP"

    while foe_crhp > 0 and my_crhp > 0:

        if my_speed > foe_speed:
            turn = 1
        else:
            turn = 0

        procced = my_input("")
        print "What will " + my_pokemon[name] + " do?"
        print "[F]IGHT"
        print "[B]AG"
        print "[P]OKEMON"
        print "[R]UN"
        print ""

        action_while = 1
        while action_while == 1:
            action = my_input("")
            if action in ['FIGHT', '0', 'F']:
                action_value  = 0
                action_while = 0
            elif action in ['BAG', '1', 'B']:
                action_value = 1
                action_while = 0
            elif action in ["POKEMON", '2', 'P']:
                action_value = 2
                action_while = 0
            elif action in ["RUN", '3', 'R']:
                action_value = 3
                action_while = 0
            else:
                print "Error. Wrong input."


        if action_value == 0:
            for move in my_pokemon[possible_moves]:
                print move[name]
                print "     PP      " + str(move[usable_pp]) + "/" + str(move[pp])
                print "     TYPE/" + move[atype]

            nopp = 0
            move_while = 1
            while move_while == 1:
                move_name = my_input("")
                info = 0
                for move in my_pokemon[possible_moves]:
                    if move_name == move[name] + " INFO" or move_name == move[name] + " DESCRIPTION" or move_name == move[name] + " info" or move_name == move[name] + " description":
                        print move[description]
                        if move[power] == 0:
                            print "POWER: --"
                        else:
                            print "POWER: " + str(move[power])
                        if move[accuracy] > 100:
                            print "ACCURACY: --"
                        else:
                            print "ACCURACY: " + str(move[accuracy])
                        info = 1
                    elif move[name] == move_name:
                        if move[usable_pp] > 0:
                            current_move = move
                            cm = move
                            move[usable_pp] += -1
                            move_while = 0
                        else:
                            print "There's no PP left for " + move[name] + "!"
                            nopp = 1
                if move_while == 1 and info == 0:
                    print "Error. Wrong input. USE CAPS!"
                if nopp == 1:
                    print "There's no PP left for that move!"

            if turn == 1:
                my_turn()
                foe_crhp += -demage
                if foe_crhp <= 0:
                    foe_crhp = 0

            if foe_crhp > 0 and my_crhp > 0:

                current_move = choice(foe[possible_moves])
                print "Wild " + foe[name] + " used " + current_move[name] + "!"

                if current_move[power] > 0:
                    hit_true = (current_move[accuracy] * my_accuracy * foe_evasion)/10000
                    hit_false = 100 - hit_true
                    hit_create = 0
                    while hit_create < hit_true:
                        hit_chance += [1]
                        hit_create += 1
                    hit_create = 0
                    while hit_create < hit_false:
                        hit_chance += [0]
                        hit_create += 1

                if current_move[power] == 0:
                    hit_true = current_move[accuracy]
                    hit_false = 100 - hit_true
                    hit_create = 0
                    while hit_create < hit_true:
                        hit_chance += [1]
                        hit_create += 1
                    hit_create = 0
                    while hit_create < hit_false:
                        hit_chance += [0]
                        hit_create += 1

                hit = choice(hit_chance)

                if hit == 0:
                    print foe[name] + "'s attack missed!"

                crit = 0
                if current_move[power] > 0 and hit == 1:
                    crit_true = current_move[critical]
                    crit_false = 100 - crit_true
                    crit_create = 0
                    while crit_create < crit_true:
                        crit_chance += [1]
                        crit_create += 1
                    crit_create = 0
                    while crit_create < crit_false:
                        crit_chance += [0]
                        crit_create += 1

                    crit = choice(crit_chance)
                    if crit == 1:
                        print "A critical hit!"



                if current_move[power] > 0 and hit == 1:
                    foe = my_pokemon

                    effective = types()


                    foe = foe_false

                if current_move[power] > 0 and hit == 1:
                    if effective == 0:
                        demage = (current_move[power]*foe_attack/my_defence)/2
                        if crit == 1:
                            demage = int(demage * 2.5)
                        my_crhp += -demage
                        print current_move[name] + " delt " + str(demage) + " demage!"

                    elif effective == 1:
                        demage = (current_move[power]*foe_attack/my_defence)*2
                        if crit == 1:
                            demage = int(demage * 2.5)
                        my_crhp += -demage
                        print current_move[name] + " delt " + str(demage) + " demage!"

                    elif effective == 2:
                        demage = current_move[power]*foe_attack/my_defence
                        if crit == 1:
                            demage = int(demage * 2.5)
                        my_crhp += -demage
                        print current_move[name] + " delt " + str(demage) + " demage!"

                if my_crhp <= 0:
                 my_crhp = 0

                if foe_crhp > 0 and my_crhp > 0:
                    much = ""

                    if current_move[effects][0] == "may":
                        may_true = choice(may)
                    else:
                        may_true = 1

                    if current_move[effects][0] == "sharply":
                        sharplay = 1
                        much = "sharply "

                    if may_true == 1:

                        for effect in current_move[effects]:

                            if effect == "lowers_attack":
                                my_attack += -my_attack1/5
                                if sharply == 1:
                                    my_attack += -my_attack1/5
                                if my_attack < my_attack1/2:
                                    my_attack = my_attack1/2
                                    print my_pokemon[name] + "'s attack can't go any lower!"
                                else:
                                    print my_pokemon[name] + "'s attack " + much + "fell!"

                            if effect == "lowers_defence":
                                my_defence += -my_defence1/5
                                if sharply == 1:
                                    my_defence += -my_defence1/5
                                if my_defence < my_defence1/2:
                                    my_defence = my_defence1/2
                                    print my_pokemon[name] + "'s defense can't go any lower!"
                                else:
                                     print my_pokemon[name] + "'s defence " + much + "fell!"

                            if effect == "lowers_speed":
                                my_speed += -my_speed1/5
                                if sharply == 1:
                                    my_speed += -my_speed1/5
                                if my_speed < my_speed1/2:
                                    my_speed = my_speed1/2
                                    print my_pokemon[name] + "'s speed can't go any lower!"
                                else:
                                    print my_pokemon[name] + "'s speed " + much + "fell!"

                            if effect == "lowers_accuracy":
                                my_accuracy += -30
                                if sharply == 1:
                                    my_accuracy += -30
                                if my_accuracy < 20:
                                    my_accuracy = 20
                                    print my_pokemon[name] + "'s accuracy can't go any lower!"
                                else:
                                    print my_pokemon[name] + "'s accuracy " + much + "fell!"

                            if effect == "lowers_evasion":
                                my_evasion += 40
                                if sharply == 1:
                                    my_evasion += 40
                                if my_evasion > 200:
                                    my_evasion = 200
                                    print my_pokemon[name] + "'s evasion can't go any lower!"
                                else:
                                    print my_pokemon[name] + "'s evasion " + much + "fell!"

                            if effect == "raises_attack":
                                foe_attack += foe_attack1/5
                                if sharply == 1:
                                    foe_attack += foe_attack1/5
                                if foe_attack > foe_attack1*2:
                                    foe_attack = foe_attack1*2
                                    print "Wild " + foe[name] + "'s attack can't go any higher!"
                                else:
                                    print "Wild " + foe[name] + "'s attack " + much + "rose!"

                            if effect == "raises_defence":
                                foe_defence += foe_defence1/5
                                if sharply == 1:
                                    foe_defence += foe_defence1/5
                                if foe_defence > foe_defence1*2:
                                    foe_defence = foe_defence1*2
                                    print "Wild " + foe[name] + "'s defense can't go any higher!"
                                else:
                                    print "Wild " + foe[name] + "'s defence " + much + "rose!"

                            if effect == "raises_speed":
                                foe_speed += foe_speed1/5
                                if sharply == 1:
                                     foe_speed += foe_speed1/5
                                if foe_speed > foe_speed1*2:
                                    foe_speed = foe_speed1*2
                                    print "Wild " + foe[name] + "'s speed can't go any higher!"
                                else:
                                    print "Wild " + foe[name] + "'s speed " + much + "rose!"

                            if effect == "raises_accuracy":
                                foe_accuracy += 40
                                if sharply == 1:
                                    foe_accuracy += 40
                                if foe_accuracy > 200:
                                    foe_accuracy = 200
                                    print "Wild " + foe[name] + "'s accuracy can't go any higher!"
                                else:
                                    print "Wild " + foe[name] + "'s accuracy " + much + "rose!"

                            if effect == "raises_evasion":
                                foe_evasion += -30
                                if sharply == 1:
                                    foe_evasion += -30
                                if foe_evasion < 10:
                                    foe_evasion = 10
                                    print "Wild " + foe[name] + "'s evasion can't go any higher!"
                                else:
                                    print "Wild " + foe[name] + "'s evasion " + much + "rose!"

                            if effect == "raises_crit":
                                foe_crit += 20
                                if sharply == 1:
                                    foe_crit += 20
                                if foe_crit > 90:
                                    foe_crit = 90
                                    print "Wild " + foe[name] + "'s critical chance can't go any higher!"
                                else:
                                    print "Wild " + foe[name] + "'s critical chance " + much + "rose!"

                print ""
                print foe[name] + " *" + foe_gender + "*     " + "Lv" + str(foe[level])
                print "     " + str(foe_crhp) + " /" + str(hitpoints(foe)) + " HP"

                print ""
                print my_pokemon[name] + " *" + my_gender + "*     " + "Lv" + str(my_pokemon[level])
                print "     " + str(my_crhp) + " /" + str(hitpoints(my_pokemon)) + " HP"


            if my_crhp > 0 and foe_crhp > 0:

                if turn == 0:

                    current_move = cm
                    my_turn()
                    foe_crhp += -demage
                    if foe_crhp <= 0:
                        foe_crhp = 0


    if foe_crhp == 0:
        print my_name + " wins!"

    if my_crhp == 0:
        print my_name + " whited out!"

    #PROGRAM-CORE ENGINE *do not change if you do not know exactly what you're doing*


if __name__ == '__main__':
    main()
