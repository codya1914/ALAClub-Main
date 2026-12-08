
# time_system.rpy


# ==============================
# Day and Time Variables
# ==============================

default time_elapsed = 0
default day_duration = 60
default day_finished = False


# ==============================
# Timer Logic
# ==============================

init python:

    def update_time():

        if store.time_elapsed < store.day_duration:

            store.time_elapsed += 1

        store.time_of_day = get_time_period().lower()

        if store.time_elapsed >= store.day_duration:

            store.day_finished = True


    def reset_day_timer():

        store.time_elapsed = 0
        store.day_finished = False
        store.time_of_day = "morning"


    def get_time_period():

        if store.time_elapsed < 15:
            return "Morning"

        elif store.time_elapsed < 30:
            return "Afternoon"

        elif store.time_elapsed < 45:
            return "Evening"

        else:
            return "Night"


    # ==============================
    # Background Selection
    # ==============================

    def get_background():

        if store.time_elapsed < 15:
            return "images/backgrounds/bedroom_day.png"

        elif store.time_elapsed < 30:
            return "images/backgrounds/computer_day.png"

        elif store.time_elapsed < 45:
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

            xalign 0.5
            yalign 0.98

            padding (20, 12)
            background Solid("#101820EE")

            vbox:

                spacing 6

                hbox:

                    spacing 30

                    text "DAY [day_number]":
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

                    xfill True
                    ysize 8

                    left_bar Solid("#67D9FF")
                    right_bar Solid("#303B48")


    else:

        use day_blackout()


# ==============================
# End of Day Blackout
# ==============================

screen day_blackout():

    add Solid("#000000")

    # Block interaction with application
    button:

        xfill True
        yfill True
        background Solid("#000000")
        action NullAction()

    vbox:

        xalign 0.5
        yalign 0.5
        spacing 25

        text "Day [day_number] Complete":

            size 45
            color "#FFFFFF"
            xalign 0.5

        textbutton "Next Day":

            xalign 0.5

            text_size 28
            text_idle_color "#60CFFF"
            text_hover_color "#FFFFFF"

            action Return("time_finished")
