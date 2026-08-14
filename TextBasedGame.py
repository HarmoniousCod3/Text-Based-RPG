#Harmony Moore

#the story is unclear and silly on purpose

#functions
#functions ending in Info determine the text output based off the visited[place] Boolean values

def tavernInfo(currentPlace): #tavern outputs
    if (currentPlace=="Tavern") and (visitedTavern==False):
        return "You have heard rumors of people grouping up to help take down the Order of the Shade.\n" \
        "'Head to the Adventurer's Guild up North. Can't miss it,' says the tavernkeeper while polishing\n" \
        "a mug for a new customer.\n"
    elif (currentPlace=="Tavern") and (visitedTavern==True):
        return "The tavern seems to be busy at this time. Doesn't seem like there's anything to do here.\n"
    
def adventurersGuildInfo(currentPlace): #adventurer's guild outputs
    if (currentPlace=="Adventurer's Guild") and (visitedAdventurersGuild==False):
        return "Once you arrive at the Adventurer's Guild, you hear the loud chattering of a variety of voices.\n"\
        "You enter through it's double doors and see that there are a few people there. It doesn't seem to be\n" \
        "too popular. There is a large board on one of the buildings' largest inner walls with the label 'Quests'\n" \
        "above it. You step towards it and what catches your eye first is a large quest scroll. The paper seems\n" \
        "quite old.\n"
    elif (currentPlace== "Adventurer's Guild") and (visitedAdventurersGuild==True):
        return "Doesn't seem like there's much for you to do here.\n"

def adventurersShopinfo(currentPlace): #adventurer's shop outputs
    if (currentPlace=="Adventurer's Shop") and (visitedAdventurersShop==False):
        return "You are greeted by a stout green-ish man reminiscent of what you assume is a goblin. They aren't very common\n" \
        "here in Moonbright. You inform him of how long your quest scroll is and in response the shopkeep gives you\n" \
        "a look of doubt. You would think that a shopkeep in the Adventurer's Guild would be up to date on what is on\n" \
        "the Quest Board. From your inventory you show him your long quest scroll and the shopkeep's eyes widen.\n" \
        "'A'right, seems like you've got a hefty job on yer hands. Here, I'll give ya this.' He gives you common items\n" \
        "that most beginner adventurers would have -- a few health potions, and a common sword and sturdy shield.\n" \
        "The shopkeeps then sends you on your way.\n" \
        "You take a look at the quest scroll before heading out.\n"
    elif (currentPlace=="Adventurer's Shop") and (visitedAdventurersShop==True):
        return "The shopkeep shoots you a toothy grin. With one eyebrow raised, he asks 'Shouldn't ya be out there\n" \
        "bein'a hero? Well go on then!' Seems like that's your cue to leave. There isn't much to do here.\n"

def mysteriousShopInfo(currentPlace):
    if (currentPlace=="Mysterious Shop") and (visitedMysteriousShop==False):
        return "You enter the door of the mysterious shop and you suddenly feel like you're gettin' the creeps. There's a\n" \
        "mysterious hooded figure staring at you. There is nothing but silence between the two of you until you decide to\n" \
        "view the four mysterious items the shopkeeps presents to you. The shopkeeps finally says, 'Take as many as you want.'\n" \
        f"Item 1 - {places[currentPlace]["Item1"]}. 250G. Drinking it gives you the effect of staring at people and turning them into stone... Forever.\n"\
        "Better plan on using a blindfold whenever you want to talk to somebody.\n" \
        f"Item 2 - {places[currentPlace]["Item2"]}. 350G. Once you hold the shield in front of yourself, it slows down enemies and renders melee attacks\n" \
        "useless against you. However it is said that if used after a long period of time, the person's vision deteriorates and eyes combine\n" \
        "into a singular eyeball.\n" \
        f"Item 3 - {places[currentPlace]["Item3"]}. 500G. A cube-shaped purple and blue gradient fruit with a steam and leaf on top. Permanently increases\n" \
        "your intelligence and gives clairvoyance, but you will be cursed with insanity for the rest of your life.\n" \
        f"Item 4 - {places[currentPlace]["Item4"]}. 1000G. A slab  of iron with a red gem on the hilt. Rumored to have helped slay even the largest\n"\
        "of creatures. Every time it is in use, the person equipped with the sword can feel themselves get heavier and heavier. This is a\n" \
        "result of slowly being pulled down to the underworld.\n" \
        "(Type buy, then enter a number to obtain an item.)\n"\
        "The shopkeep stares at you patiently. Almost as if they were staring into your soul...\n"
    elif (currentPlace=="Mysterious Shop") and (visitedMysteriousShop==True):
        return "You head in to the mysterious shop but- There's no one here anymore...? Everything is gone...\n"

def villageInfo(currentPlace): #village info outputs
    if (currentPlace=="Small Village Near Moonbright") and (visitedVillage==False):
        text="You arrive at a no-name village West of the Moonbright Tavern. The fields of this place seem almost barren. According to\n"\
        "the scroll, you're needed here by some swordsman, but for what exactly? You head inside of an inn which just\n"\
        "so happens to be open. The barkeep looks at you suspiciously before you ask him about the swordsman of this\n"\
        "village. He points over to one of the tables and you see someone alone by themselves drinking a mug of beer.\n"\
        "That's depressing.\n"\
        "You walk over to the swordsman and inform him of your quest, and without hesitation he joins your party! He\n"\
        "offers you a map to the goblin camp and allows for you to lead the way. You look down at his hand with the\n"\
        "map. You should probably take that.\n"
        party.append("Unnamed Swordsman")
        return text
    elif (currentPlace=="Small Village Near Moonbright") and (visitedVillage==True) and (visitedMansion==True):
        return "There's nothing left for you to do here."
    elif (currentPlace=="Small Village Near Moonbright") and (visitedVillage==True) and (visitedCamp==True):
        text= "You head back to the village. The people cheer for you and the swordsman's arrival, and the elder\n" \
        "of the village hands over a large sack of gold! Nice.\n" \
        "Rumor has it that there are ghosts and spirits who haunt the abandoned mansion in the north from this village.\n"
        return text

def goblinCampInfo(currentPlace): #goblin camp outputs
    if (currentPlace=="Goblin Camp") and (visitedCamp==False):
        return "On your way to the goblin camp, the unnamed swordsman informs you about the goblin camp nearby the village.\n"\
        "Initially they weren't much trouble before. Guards were wary and scouts made sure to keep an eye on the area near the camp.\n"\
        "It was only recently that something suspicious has been going on with the camp, given the fact that they started\n"\
        "extending closer and closer to the village's territory. It has gotten to the point where the goblins have decided to\n"\
        "take up the water resources and creating structures that cause the water to flow mostly to their camp from the village's river.\n"\
        "You both arrive at the camp and notice that there's a dark aura emanating from the entire place. You're getting bad\n"\
        "bad vibes from this place already...\n"\
        "You and the swordsman sneak inside the camp and hear chants coming from the middle of the dark source. As you get closer\n"\
        "you see a few people in hooded, long robes draped to the floor surrounding an altar. Seems like they were in the middle\n" \
        "of a ritual of some sorts. You go ahead and interrupt by sneaking up on one of the mysterious people and taking them down.\n"\
        "At least that's one of them down. Suddenly a large shadow is hovering over you...\n"\
        "One out of the three cult leaders has revealed himself to you. He's just a regular Goblin King with the ability\n"\
        "to cast spells or whatever. You couldn't be bothered to listen to him, so you and the swordsman ended up slaying\n"\
        "the Goblin King while he was in the middle of some cryptic monologue. One cult leader down, two more to go.\n" \
        "You see some items worth taking.\n"
    elif (currentPlace=="Goblin Camp") and (visitedCamp==True):
        return "Doesn't seem like there's anything else to steal from here... Or do here, for that matter.\n"
    
def mansionInfo(currentPlace): #abandoned mansion outputs
    if (currentPlace=="Abandoned Mansion") and (visitedMansion==False):
        return "You and the unnamed swordsman arrive at the abandoned mansion. Already the both of you get the creeps\n" \
        "from just standing near the entrance. A shiver goes down your spine as the front door suddenly shuts closed.\n" \
        "Haunted lettering jitters across the walls along with drawings to accompany the text. While walking throughout\n" \
        "the mansion, you notice that it's depicting the three cult leaders from the Order of the Shade. One was used as\n" \
        "a puppet -- Which you assume is the Goblin King. The second, a female necromancer. And the third... Well, you're\n" \
        "not sure what to make of this third drawing??? It looks like some kind of cosmic eldritch abomination thing...\n" \
        "You'll call the third leader Cea for short in your head.\n"\
        "The drawings now depict a blurry orb surrounded by light shining on to the three cult leaders, as well as Dinia herself.\n" \
        "Above the orb says... 'Celestia?' Is that a person or is this really just some spherical magical entity?\n" \
        "It looks like they're in pain. Maybe this weird wizard-y orb is the key to sealing off Dinia and her little minions.\n" \
        "The drawings of Dinia and her three little stooges slowly disappear off the wall, and the drawing of the orb dims\n" \
        "until its a gray little ball.\n"\
        "The wall rises from the floor and reveals a long dark hallway. The unnamed swordsman decides to rush in first\n" \
        "with no questions asked and you follow him. You are both led to a pitch dark room with a pedestal in the middle.\n" \
        "You get closer to it and a light shines brightly on the pedestal, revealing a... Red ball and a box with a square-shaped\n" \
        "hole in it. Isn't this a baby's game???\n"\
        "You jam the red ball inside the box through the square hole. Brute force seems to be your friend. The light flickers off\n" \
        "and within a split second it flickers back on, revealing a... Staff??? A staff in the shape of a toothbrush?\n" \
        "Ahead of the pedestal there's an exit, but something is telling you to grab that staff. But before you do that,\n" \
        "you notice that there's some kind of hint on your guest scroll now. You'll have to head to the cemetery\n" \
        "for more information.\n"
    elif (currentPlace=="Abandoned Mansion") and (visitedMansion==True):
        return "You're here where the abandoned mansion was, but... There is nothing here at all! Nothing but a bunch of\n" \
        "rubble. You swear there was something here before...!? Oh well. There's nothing to do here now...\n"
        
def minesInfo(currentPlace):
    if (currentPlace=="Underground Mines") and (visitedMines==False):
        return "Your party arrives at the mines which leads to the cemetery and notice that there are a lot of people\n" \
        "outside of the mines. Many seem exhausted or seriously injured. A feminine high elf with a hard hat jogs up to\n" \
        "your party covered completely covered in dark soot and holding a pickaxe. She seems to be relieved seeing a pair\n" \
        "of adventurers and is begging for your help. Deep in the mines is a passage that has been deliberately blocked\n" \
        "by boulders. The miners did everything they could to try and pick away at the rocks, but they're unfortunately\n" \
        "not capable of chipping off even the littlest piece of sediment. Hands don't work. Pickaxes don't work- not even\n" \
        "their trusty explosives helped.\n"\
        "Sounds like there's some kind of magic barrier is keeping them from doing any kind of damage. You let out a sigh\n" \
        "knowing that this is keeping you from progressing. The high elf recommends that you head south of the tavern for\n" \
        "help from some magical being. You nod and your party heads out. You wonder why the workers at the mines haven't\n" \
        "bothered going there themselves.\n"
    elif (currentPlace=="Underground Mines") and (visitedMines==True) and (visitedForest==True):
        return "Your party arrives at the mines once more. The workers are happy to see you, and urge you to move quickly.\n" \
        "With your newly enhanced items, you should be able to break through this barrier no problem now. The wizard on your\n" \
        "team chants a spell and chants a spell, and you see the barrier shatter into pieces. The workers immediately get to\n" \
        "work at the mine to break through the entrance. You head in but notice some people... Flying? Above your head while screaming.\n" \
        "You look ahead to notice that there's a gigantic crystal construct making a mess of the place. Maybe this was the thing that\n" \
        "caused the blockage. Physical attacks doesn't seem to affect it...\n" \
        "You then take out the rare arcanic staff you got from the abandoned mansion. Okay, it's just a regular giant toothbrush.\n" \
        "But surely your wizard party member could do something with it?\n" \
        "You hand it over to them and stare hoping something comes of it. You're both looking at each other in panic.\n" \
        "while the swordsman in your party is only ever putting himself in danger by trying to slash at it. Brute force isn't\n"\
        "gonna work here this time pal."\
        "The crystal golem is heading closer and closer to your party. Suddenly, the comically large toothbrush staff shines\n" \
        "a bright beam of red, white, and blue toothpaste at the golem. It frosts over the golem, encasing it in some fresh minty\n" \
        "ice. Doesn't seem like it'll be moving any time soon...\n" \
        "The swordsman seems exhausted, and the wizard is shaken up. Your party takes a moment to catch their breath for a moment\n" \
        "before moving through the mines and to the cemetery. On your way, you see some items that capture your eye.\n"
    else:
        return "You shouldn't be here right now. Head to the forest South of the Tavern."
     
def forestInfo(currentPlace):
    if (currentPlace=="Mystical Forest") and (visitedForest==False) and (visitedMines==True):
        party.append("Wizard Girl")
        return "Your party arrives at the forest and notice how many little lights resemblent of pixies and fairies blink in and\n" \
        "out of the air. They look colorful. Quiet whispers and giggling can be heard. Deeper into the forest you spot a large magenta tulip\n" \
        "bulbing out from the forest floor. You walk up to it and poke it and the petals sprout. There is a tall woman covered in flowers\n" \
        "directly in the middle of where the tulip bulb originally was. She looks at you with curiosity as you explain\n" \
        "that you need help at the mines, and you were told to come here on behalf of a high elf woman. The nameless flower\n" \
        "woman's eyes widen slightly and her eyebrows are raised in curiosity, mumbling something about a sister...? She\n" \
        "offers to enhance your armor and current abilities to help break through the barrier, and even offers allowing a\n" \
        "wizard girl to join your party. You shrug and agree, seeing that your current party is lacking in magical ability.\n" \
        "Your party's strength has enhanced. You thank the flower woman and head off along with your new party member.\n" \
        "(The strength/armor enchancements count as an item, so... You should pick it up, I think.)\n"
    elif (currentPlace=="Mystical Forest") and (visitedForest==True):
        return "You arrive at the mystical forest full of pixies and fairies again. Doesn't seem like there is anything else\n" \
        "you could do here, unless you want more enhancements... But even when you try to poke at the flower bulb, no one comes\n" \
        "out. Strange. Maybe she's just tired for the day.\n"
    else:
        return "Hey, you're not supposed to bere here yet. Go back to the Tavern!\n"
    
def cemeteryInfo(currentPlace):
    if (currentPlace=="Cemetery") and (visitedCemetery==False):
        return "Your party arrives at the cemetery, and that same dark aura you saw earlier at the goblin camp is here in this\n" \
        "cemetery. There is a mysterious hooded figure under a large willow tree near a mausoleum. Before you bother to approach\n" \
        "this person and interrogate them you hear bones rattling and teeth clacking against each other. Your party looks around\n" \
        "and you notice that there are skeletons rising from the ground. Some have swords, others have bows. You prepare for battle\n" \
        "and wipe out the skeletons, but they just kept coming back up. You then focus on who you assume is the necromancer and distract\n" \
        "them from their summoning by tackling them to the ground. The skeletons finally don't get up again, and you take the hood off\n" \
        "of the perpetrator. Your eyes widen in shock when you realize that this necromancer seems to already  be dead? A black mist\n" \
        "comes from their pale blue, chapped lips and over your face.\n" \
        "'Celestia is hidden within you.'\n" \
        "Those are the words you hear as the mist goes over your face. The necromancer disintegrates into dust, but leaves the\n" \
        "necromancer staff behind. Your wizard friend picks it up in exchange for the toothbrush staff, handing it over to you.\n"
    elif (currentPlace=="Cemetery") and (visitedCemetery==True):
        return "Nothing here but bones and graves. It's not a good look to be a graverobber either, so don't bother getting\n" \
        "anything in here after the necromancer encounter buddy.\n"

#general functions

def getItem(currentPlace): #user retrieving item
    if userCommand[0]=="Get" and ("Item" in places[currentPlace]): #if first word says 'get', and theres an item in the place,
        inventory.append(places[currentPlace][userCommand[1]]) #add item to user's inventory
        return f"You got {places[currentPlace].pop("Item")}!\n" #removes item from dict, returns its name (value)
    elif "Item" not in places[currentPlace]: #if there are no items, output text below
            return "You don't see anything here worthy of grabbing or stealing.\n"
    else:
        return "Invalid. Try again."

def information(): #prints background story of game
    return "You are currently at the Tavern. Growing up, you’ve resided in a city named Moonbright\nthat’s famous for barely having access to sunlight due to the high,\ntall trees that block the rays of the sun.\n"\
    "Moonbright borders the outskirts of the Astereal Kingdom which is currently overrun by a corrupt\ncult – Order of the Shade -- who worship a deity named Dinia, known to be the Deity of Shadows and Void.\n"\
    "They have been around since you were born and your family has warned you about their teachings,\nmaking sure you were not to go outside after certain times of the night.\n"\
    "Nighttime is when the Shades – members of the cult – kidnap townsfolk and force them to be a part\nof the group, or for rumored sacrificial rites.\n"\
    "Your relatives have mysteriously disappeared one by one as your family is known to be against the\nOrder of Shade’s teachings.\n"\
    "Now you’re all alone.\n"\
    "You aim to take down the cult’s 3 leaders before influence starts to spread outside of the kingdom.\n"

def how2Play(): #outputs controls for user
    if userCommand[0]=="Help":
        text= f"Type 'Help' for controls.\n" \
        "Type 'Get Item' to grab something (or a few things).\n" \
        "Type 'Go North/South/East/West' to go somewhere.\n"
        return text

def endings(inventory,running=True): #outputs diff endings based on stuff in inventory
    if ("A Bottle of Medusa's Blood" or "Cyclops Shielding Eye" or "Fruit of Knowledge" or "Sword of the Befallen" in inventory) and (running==True):
        running=False #secret end
        return "Your party arrives at the Order of the Shade's secret hideout. You all do your best to try and take\n" \
        "the cult down, but it's no use. You consider taking one of the mysterious items in your inventory...\n" \
        "You use the item and suddenly feel a burst of strength. You overpower Dinia and her minions. Your party\n" \
        "shouts in celebration, but you don't feel like yourself anymore after using that thing from the shopkeep.\n" \
        "You hear whispers in your head. They're loud. And they want you to help carry on Dinia's legacy...\n" \
        "This is where your journey ends. Goodbye for now! :)"
    elif len(inventory)<8 and (currentPlace=="Cult's Secret Hideout") and (running==True):
        running=False #ends game
        return "Your party arrives at the Order of the Shade's secret hideout. You all do your best to try and take the\n" \
        "cult down and stop the ritual to unseal Dinia, however your party falls one by one.\n" \
        "You failed to take down the Order of the Shade. The world will succumb to the shadows. Better luck next time...\n" \
        "This is where your journey ends. Goodbye.\n"
    else:
        running=False #ends game
        return "Your party arrives at the Order of the Shade's secret hideout. You all coordinate how to use each\n" \
        "item in your inventory against Dinia and her minions. You were able to take them all down with the strategies\n" \
        "you came up with along with your party. When you arrive back in Moonbright, everyone celebrates your success\n" \
        "and you are now known as the three legendary heroes of the Astereal Kingdom.\n" \
        "Good job on beating the game! Maybe try typing 'look' in the Adventurer's Shop next time...?"


#places user can go to
places={
        "Tavern": {
                   "North": "Adventurer's Guild",
                   "South": "Mystical Forest",
                   "East": "Underground Mines",
                   "West": "Small Village Near Moonbright"
                   },

        "Adventurer's Guild":{
                              "South":"Tavern",
                              "East":"Adventurer's Shop",
                              "Item":"Long Quest Scroll"
                              },

        "Adventurer's Shop":{
                            "West":"Adventurer's Guild", 
                            "South":"Mysterious Shop",
                            "Item":"Common/Uncommon Items such as health potions, weapons, and a shield"
                            },

        "Underground Mines":{
                             "West":"Tavern",
                             "South":"Cemetery",
                             "Item":"Treasure Box and Belt of Orc Strength"
                             },

        "Small Village Near Moonbright":{
                                            "North":"Abandoned Mansion",
                                            "South":"Goblin Camp",
                                            "East":"Tavern",
                                            "Item":"Map"
                                            },

        "Abandoned Mansion":{
                            "South":"Small Village Near Moonbright",
                             "Item":"Very Rare Arcane Staff"
                             },

        "Goblin Camp":{
                       "North":"Small Village Near Moonbright",
                       "Item": "Great Sword, Shield, Leather Armor, Tome, Piece of Paper"
                       },

        "Mystical Forest":{
                           "North":"Tavern", 
                           "East":"Cemetery",
                           "Item":"Armor/Ability Enhancements"
                           },

        "Cemetery":{
                    "North":"Underground Mines",
                    "South":"Cult's Secret Hideout",
                    "Item": "Mythical Book, Wand"
                    },

        "Cult's Secret Hideout":{"North":"Cemetery"},

        "Mysterious Shop":{
                        "North":"Adventurer's Shop",
                        "Item1":"A Bottle of Medusa's Blood",
                        "Item2":"Cyclops Shielding Eye",
                        "Item3":"Fruit of Knowledge",
                        "Item4":"Sword of the Befallen"
                        }
}

#Boolean values for whether or not player already visited places
#Outputs different text based off True/False values
visitedTavern=False
visitedAdventurersGuild=False
visitedAdventurersShop=False
visitedVillage=False
visitedCamp=False
visitedMansion=False
visitedMines= False
visitedForest= False
visitedCemetery=False
visitedMysteriousShop=False

items=["Item1","Item2","Item3","Item4"]#list for mysterious shop
currentPlace="Tavern" #sets player's current place
inventory=[] #empty list to track items
party=[] #empty list to track party members
running=True #condition for game to continue running
gold=0 #amount of gold user has

#displays party members, tracks inventory, & displays current place
print(f"Current Party Members: {party}\nCurrent Inventory: {inventory}\nCurrently at: {currentPlace}\nGold: {gold}G\nType 'Help' for controls.")
print("---------------------------------------")
print(f"{information()}\n{tavernInfo(currentPlace)}") #output how to play + starting text
visitedTavern=True #set to true to output diff text later

#game loop
while running==True: #if game is still running

    print(f"Current Party Members: {party}\nCurrent Inventory: {inventory}\nCurrently at: {currentPlace}\nGold: {gold}G\nType 'Help' for controls.")
    userCommand=input("What will you do?:\n>").title().split()
    print("---------------------------------------")

    if userCommand[0].title()=="Go": #determines if first part of sentence has the word "go" in it
        userMovement= userCommand[1] #stores user's movement in variable

        if userMovement in places[currentPlace]: #if second element is in the rooms' values, then move rooms
            currentPlace=places[currentPlace][userMovement] #moves player to different room
            print(f"You go to the {currentPlace}.\n")

            if currentPlace=="Adventurer's Guild": #detects if player is in Adventurer's Guild
                print(adventurersGuildInfo(currentPlace))
                visitedAdventurersGuild= True

            elif currentPlace=="Adventurer's Shop": #detects if player is in shop
                print(adventurersShopinfo(currentPlace))
                visitedAdventurersShop= True
            
            elif currentPlace=="Mysterious Shop":
                print(mysteriousShopInfo(currentPlace))
                visitedMysteriousShop=True

            elif currentPlace=="Tavern": #detects if player is in tavern
                print(tavernInfo(currentPlace))

            elif currentPlace=="Small Village Near Moonbright":  #detects if player is in village
                print(villageInfo(currentPlace))
                if visitedVillage==True and gold<=500:
                    gold+=500
                visitedVillage=True

            elif currentPlace=="Goblin Camp": #detects if player is in goblin camp
                print(goblinCampInfo(currentPlace))
                visitedCamp= True
                gold+=500

            elif currentPlace== "Abandoned Mansion": #detects if player is in mansion
                print(mansionInfo(currentPlace))
                visitedMansion=True
            
            elif currentPlace== "Underground Mines": #detects if player is in mines
                print(minesInfo(currentPlace))
                visitedMines= True
            
            elif currentPlace=="Mystical Forest": #detects if player is in forest
                print(forestInfo(currentPlace))
                visitedForest=True

            elif currentPlace=="Cemetery": #detects if player is in cemetery
                print(cemeteryInfo(currentPlace))

            elif currentPlace=="Cult's Secret Hideout": #detects if player is in cult hideout
                print(endings(inventory,running))
                break #exits while loop after reaching the ending

        else: #if user types invalid command, force them to try again
            print(f"You can not go there. You are still in the {currentPlace}. Try again.\n")

    elif userCommand[0].title()=="Info":
        print(information()) #calls information
    
    elif userCommand[0].title()=="Help": #informs controls
        print(how2Play())
    
    elif userCommand[0].title()=="Get": #grab item
        print(getItem(currentPlace))
    
    elif (userCommand[0]=="Buy") and (currentPlace=="Mysterious Shop"): #buy item
        userChoice=int(input("Enter a number:\n>")) #prompts user to enter a number to buy from the list

        if (userChoice==[1 or 2 or 3 or 4]) and 250>gold: #if user chooses something without any money
            print("You cannot buy that.")
        elif userChoice==1 and gold>=250:#subtracts gold after choosing item
            gold-=250
            inventory.append(places[currentPlace][items[userChoice-1]]) #add item to inventory
            print(f"You got {places[currentPlace][items[userChoice-1]]}!\n") #displays what user acquired
        elif userChoice==2 and gold>350:#subtracts gold after choosing item
            gold-=350
            inventory.append(places[currentPlace][items[userChoice-1]]) #add item to inventory
            print(f"You got {places[currentPlace][items[userChoice-1]]}!\n")
        elif userChoice==3 and gold>500: #subtracts gold after choosing item
            gold-=500
            inventory.append(places[currentPlace][items[userChoice-1]]) #add item to inventory
            print(f"You got {places[currentPlace][items[userChoice-1]]}!\n")
        elif userChoice==4 and gold>=1000: #subtracts gold after choosing item
            gold-=1000
            inventory.append(places[currentPlace][items[userChoice-1]]) #add item to inventory
            print(f"You got {places[currentPlace][items[userChoice-1]]}!\n")
        else: #user cant buy item
            print("You can't buy that.")
        visitedMysteriousShop=True

    elif (userCommand[0].title()=="Look") and (currentPlace=="Adventurer's Shop"): #secret ending
        print("You notice that there is a dark door on the southern wall of the adventurer's\n" \
        "shop. The shopkeep lets you know there is a person temporarily selling some super rare items in\n" \
        "the adventurer's shop so that he could get some extra gold coins in his pocket.\n")
    
    elif "Exit" in userCommand: #if user types exit
        userCommand= input("Are you sure you want to end your journey so early on...?\nType 'yes' to quit or 'no' to continue.\n>").title() #prompts user to type yes or no
        if userCommand=="Yes":
            print("For some reason you just decide to give up and move far away to a small kingdom no one could possibly know about.\n"
                  "You failed to help fight off the Order of the Shade and allowed for the influence of Dinia to spread.\n" \
                  "Astereal is now known as a fallen kingdom. Maybe someone else could take your place next time...")
            break #breaks while loop
        elif userCommand=="No": #continues the game
            print("Good. Now where were we?\n")

    else: #if user types something other than what is allowed in game
        print("Invalid command. Try again.\n")
    print("---------------------------------------")
