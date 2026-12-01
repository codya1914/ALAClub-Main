
# Online Connections - Visual Novel

# Animations

transform talking:
    yoffset 0
    ease 0.3 yoffset -15
    ease 0.3 yoffset 0
    repeat

transform still:
    yoffset 0


# Characters
define mc = Character("[player_name]")
define friend = Character("[friend_name]")
define narrator = Character(None)

# Player information
default player_name = "Player"
default friend_name = "Mike"

image friend = "images/characters/sean.png"

# Backgrounds
image bg bedroom = "images/backgrounds/bedroom_day.png"
image bg computer = "images/backgrounds/computer_day.png"
image bg outside = Solid("#697c91")

# Start of the game
label start:

    scene bg bedroom

    play music "12 PM.mp3" fadein 2.0

    narrator "..."

    narrator "The sound of an alarm slowly pulls you out of sleep."

    narrator "Another morning. Another day."

    $ player_name = renpy.input(
        "What is your name?",
        default="Player",
        length=20
    ).strip()

    if player_name == "":
        $ player_name = "Player"

    mc "Well, time to get up."

    narrator "You reach for your phone and check your notifications."

    scene bg computer

    narrator "After getting ready, you sit down at your computer."

    narrator "A message notification appears."

    $ friend_name = renpy.input(
        "What is your freinds name?",
        default="Mike",
        length=20
    ).strip()

    if friend_name == "":
        $ friend_name = "Mike"

    show friend at right, talking

    friend "Hey! Are you there?"

    show friend at right, still

    mc "Yeah, what's up?"

    show friend at right, talking

    friend "I found something I think you'd like."

    show friend at right, still

    mc "What is it?"

    show friend at right, talking

    friend "It's this new online friendship platform."

    friend "You can meet people, talk, and make new friends."
    
    show friend at right, still

    mc "You know I don't usually do stuff like that."

    show friend at right, talking

    friend "Come on! Just give it a try."
    
    show friend at right, still

    mc "..."

    stop music fadeout 2.0

    hide friend
        menu:
        "Download the platform":
            mc "Fine. I'll give it a shot."
            jump download_platform

        "Tell [friend_name] you're not interested":
            mc "I don't really think it's for me."

            show friend at right, talking

            friend "That's fair. Just thought I'd ask."

            friend "I'll talk to you later!"

            hide friend

            jump ending_safe


label download_platform:

    narrator "You open the website and begin downloading the application."

    narrator "A registration screen appears."

    mc "Well... here goes nothing."

    narrator "You have officially joined the platform."

    narrator "Little do you know, this decision will change your life."

    jump game_continues


label game_continues:

    scene bg computer with fade

    centered "{size=40}Day 1{/size}"

    narrator "Welcome to Online Connections."

    narrator "You have three new friend requests."

    narrator "Talon, Sean, and Cody."

    mc "Well, I guess it's time to meet some new people."

    centered "Your story is just beginning."

    return