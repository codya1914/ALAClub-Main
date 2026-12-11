
# script.rpy

define mc = Character("[player_name]")
define friend = Character("[friend_name]")


# -------------------------
# Beginning of Game
# -------------------------

label start:

    scene bedroom_day with fade

    $ player_name = renpy.input("What is your name?", length=20).strip()

    if player_name == "":
        $ player_name = "Player"

    $ friend_name = renpy.input("What is your friend's name?", length=20).strip()

    if friend_name == "":
        $ friend_name = "Mike"

    "It's the beginning of another normal day."

    friend "Hey [player_name], have you heard about that new social app?"

    mc "No. What is it?"

    friend "I've been using it lately."

    friend "You should download it. We can talk on there."

    menu:

        "Download the application":

            $ platform_installed = True
            $ platform_was_installed = True
            $ change_risk(5)

            mc "Alright. I'll download it."

            "You download and install the application."

            jump open_platform

        "Don't download it yet":

            mc "Maybe later."

            friend "Alright. Just let me know."

            jump ending_safe

# -------------------------
# Open Application
# -------------------------

label open_platform:

    scene computer_day

    $ platform_open = True
    $ show_settings = False

    $ renpy.retain_after_load()

    call screen online_connections

    $ platform_open = False
    $ show_settings = False

    if _return == "uninstalled":

        jump platform_uninstalled

    if oc_ready_to_finish():

        jump evaluate_ending

    jump next_day

# -------------------------
# Uninstall Application
# -------------------------

label platform_uninstalled:

    $ platform_installed = False

    scene computer_day

    "You uninstall the application."

    mc "Maybe this was the better choice."

    jump evaluate_ending


# -------------------------
# Day Transition
# -------------------------

# -------------------------
# Day Transition
# -------------------------

label next_day:

    if day_number >= oc_max_days:

        jump evaluate_ending

    scene black with fade

    $ day_number += 1
    $ reset_day_timer()

    show text "{color=#FFFFFF}{size=45}Day [day_number]{/size}{/color}" at truecenter

    pause 2.0

    hide text

    scene bedroom_day with fade

    jump day_start


# -------------------------
# Beginning of Each Day
# -------------------------

label day_start:

    scene bedroom_day

    if day_number == 2:

        "The next morning arrives."

        mc "I wonder what's going on today."

    else:

        "Another day begins."

    if platform_installed:

        menu:

            "Open the application":

                jump open_platform

            "Leave the computer alone":

                jump next_day

    else:

        jump ending_safe
