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

define talon = Character("Talon")
define sean = Character("Sean")
define cody = Character("Cody")


# Player Information

default player_name = "Player"
default friend_name = "Mike"


# Character Images

image friend = "images/characters/sean.png"


# Backgrounds

image bg bedroom = "images/backgrounds/bedroom_day.png"
image bg computer = "images/backgrounds/computer_day.png"
image bg outside = Solid("#697c91")


# Start of the Game

label start:

    scene black

    "Testing the Online Connections UI."

    call screen online_connections

    "You closed the application."

    return

label start2:

    scene bg bedroom

    play music "12 PM.mp3" fadein 2.0

    narrator "..."

    narrator "The sound of an alarm slowly pulls you out of sleep."

    narrator "Another morning. Another day."

    $ player_name = renpy.input("What is your name?", default="Player", length=20).strip()

    if player_name == "":
        $ player_name = "Player"

    mc "Well, time to get up."

    narrator "You reach for your phone and check your notifications."

    scene bg computer

    narrator "After getting ready, you sit down at your computer."

    narrator "A message notification appears."

    $ friend_name = renpy.input("What is your friend's name?", default="Mike", length=20).strip()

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
            jump download_platform

        "Tell [friend_name] you're not interested":
            jump decline_platform


# Download the Platform

label download_platform:

    mc "Fine. I'll give it a shot."

    narrator "You open the website and begin downloading the application."

    narrator "A registration screen appears."

    mc "Well... here goes nothing."

    narrator "You have officially joined the platform."

    narrator "Little do you know, this decision will change your life."

    jump talon_story


# Decline the Platform

label decline_platform:

    mc "I don't really think it's for me."

    show friend at right, talking

    friend "That's fair. Just thought I'd ask."

    friend "I'll talk to you later!"

    hide friend

    jump ending_safe


# Main Storyline FOR NOW --------------------

label game_continues:

    scene bg computer with fade

    centered "{size=40}Day 1{/size}"

    narrator "Welcome to Online Connections."

    narrator "You have three new friend requests."

    narrator "Talon, Sean, and Cody."

    mc "Well, I guess it's time to meet some new people."

    centered "Your story is just beginning."

    jump talon_story

# Talon - Character Storyline

default talon_information_shared = False

label talon_story:

    scene bg computer with fade

    talon "Hey! I haven't seen you on here before."

    mc "Yeah, I just downloaded the app today."

    talon "Nice! Welcome to the platform."

    mc "Thanks!"

    narrator "You spend some time talking with Talon."

    narrator "The conversation seems friendly."

    scene bg bedroom with fade

    narrator "After a long day, you decide to go to sleep."

    scene black with fade

    centered "{size=40}Day 2{/size}"

    scene bg computer with fade

    narrator "You have another message from Talon."

    talon "Hey! How's your day going?"

    mc "Pretty good. How about you?"

    talon "Not too bad."

    narrator "As the conversation continues, Talon asks for your home address."

    menu:
        "Share your address":

            $ talon_information_shared = True

            mc "Sure, I can tell you."

            narrator "You share your address with Talon."

        "Keep your address private":

            $ talon_information_shared = False

            mc "Sorry, I'm not comfortable sharing that."

            narrator "You decide to keep your information private."

    narrator "Eventually, the conversation comes to an end."

    scene bg bedroom with fade

    narrator "You begin thinking about your interactions on the platform."

    jump ending_talon