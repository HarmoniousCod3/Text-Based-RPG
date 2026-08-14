places= {"Tavern": {"name":"Tavern", "North":"Adventurer's Guild", "West":"Small Village near Moonbright", 
                    "East":"Underground Mines", "South":"Mystical Forest"}}
directions=["North","South","East","West"]
currentPlace= places["Tavern"]
running=True
print("Growing up, you've resided in a city named Moonbright that's famous for barely having access to sunlight due to the high, tall trees that block the rays of the sun. Moonbright borders the outskirts of the Astereal Kingdom which is currently overrun by a corrupt cult - Order of the Shade - who worship a deity named Dinia, known to be the Deity of Shadows and Void.")
while running==True:
    print(f"You are currently at {places{"names"}}")
    userCommand= input("What do you want to do next?\n")