
# ==============================
# Day and Time Variables
# ==============================

default day = 1
default time_elapsed = 0
default day_duration = 60
default day_finished = False


# ==============================
# Timer Logic
# ==============================

init python:

    def update_time():
        global time_elapsed, day_finished

        if time_elapsed < day_duration:
            time_elapsed += 1

        if time_elapsed >= day_duration:
            day_finished = True
            renpy.show_screen("day_blackout")


    def next_day():
        global day, time_elapsed, day_finished

        day += 1
        time_elapsed = 0
        day_finished = False

        renpy.hide_screen("day_blackout")


    def get_time_period():

        if time_elapsed < 15:
            return "Morning"

        elif time_elapsed < 30:
            return "Afternoon"

        elif time_elapsed < 45:
            return "Evening"

        else:
            return "Night"


    # ==============================
    # Background Selection
    # ==============================

    def get_background():

        if time_elapsed < 15:
            return "images/backgrounds/bedroom_day.png"

        elif time_elapsed < 30:
            return "images/backgrounds/computer_day.png"

        elif time_elapsed < 45:
            return "images/backgrounds/computer_sunset.png"

        else:
            return "images/backgrounds/computer_night.png"


# ==============================
# Timer Interface
# ==============================


screen day_timer():

    if not day_finished:

        timer 1.0 repeat True action Function(update_time)

        frame:

            xalign 0.98
            yalign 0.02

            padding (20, 12)
            background Solid("#101820EE")

            vbox:

                spacing 6

                text "DAY [day]":
                    size 24
                    color "#FFFFFF"
                    bold True

                text "[get_time_period()]":
                    size 20
                    color "#67D9FF"

                text "Time Remaining: [day_duration - time_elapsed]s":
                    size 18
                    color "#DDDDDD"

                bar:
                    value AnimatedValue(
                        value=day_duration - time_elapsed,
                        range=day_duration,
                        delay=0.2
                    )
                    xsize 200
                    ysize 8
                    left_bar Solid("#67D9FF")
                    right_bar Solid("#303B48")

    else:

        # Cover the entire screen
        add Solid("#000000")

        # Prevent interaction with the computer
        button:
            xfill True
            yfill True
            background None
            action NullAction()

        # End of day interface
        vbox:

            xalign 0.5
            yalign 0.5
            spacing 25

            text "Day [day] Complete":
                size 45
                color "#FFFFFF"
                xalign 0.5

            textbutton "Next Day":
                xalign 0.5
                action Function(next_day)

screen day_blackout():

    zorder 1000
    modal True

    add Solid("#000000")

    vbox:

        xalign 0.5
        yalign 0.5
        spacing 25

        text "Day [day] Complete":
            size 45
            color "#FFFFFF"
            xalign 0.5

        textbutton "Next Day":
            xalign 0.5
            action Function(next_day)
