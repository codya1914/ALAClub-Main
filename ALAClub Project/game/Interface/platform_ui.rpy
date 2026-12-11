
screen online_connections():

    modal True

    # Room background
    add get_background()

    # Slightly darken the room
    add Solid("#00000055")

    # Main application window
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1100
        ysize 620

        padding (12, 12)
        background Solid("#252832EE")

        vbox:
            spacing 10

            # -------------------------
            # TOP BAR
            # -------------------------

            frame:
                xfill True
                ysize 65
                background Solid("#303440")

                fixed:

                    text "Online Connections":
                        size 32
                        bold True
                        color "#60CFFF"
                        xalign 0.02
                        yalign 0.5

                    hbox:
                        xalign 0.98
                        yalign 0.5
                        spacing 25

                        text "Day [day_number]":
                            size 22
                            color "#FFFFFF"
                            yalign 0.5

                        textbutton "Settings":
                            text_size 20
                            text_idle_color "#E2E8F0"
                            text_hover_color "#60CFFF"

                            action SetVariable("show_settings", True)

            # -------------------------
            # MAIN CONTENT
            # -------------------------

            hbox:
                spacing 10

                # CONTACT LIST
                frame:
                    xsize 250
                    ysize 520
                    padding (15, 15)
                    background Solid("#20232B")

                    fixed:

                        vbox:
                            spacing 15
                            xfill True

                            text "Messages":
                                size 28
                                bold True
                                color "#FFFFFF"

                            null height 10

                            for contact in ["mike", "talon", "sean", "cody"]:

                                button:
                                    xfill True
                                    padding (6, 8)
                                    background Solid("#354D63" if selected_chat == contact else "#20232B")
                                    hover_background Solid("#303D50")
                                    action SetVariable("selected_chat", contact)

                                    hbox:
                                        spacing 7
                                        yalign 0.5

                                        text "●":
                                            size 16
                                            yalign 0.5
                                            color ("#888888" if oc_is_offline(contact) else "#90EE90")

                                        text oc_name(contact):
                                            size 22
                                            xmaximum 150
                                            yalign 0.5
                                            color ("#60CFFF" if selected_chat == contact else "#E2E8F0")
                                            substitute False

                                        if contact == "mike" and oc_friend_unread() > 0:
                                            frame:
                                                padding (5, 2)
                                                yalign 0.5
                                                background Solid("#354D63")
                                                text str(oc_friend_unread()):
                                                    color "#60CFFF"
                                                    size 16

                        # Close application
                        textbutton "Close App":
                            xalign 0.5
                            yalign 1.0

                            text_size 22
                            text_idle_color "#FF8585"
                            text_hover_color "#FFFFFF"

                            action [
                                SetVariable("show_settings", False),
                                Return("closed")
                            ]

                # -------------------------
                # MESSAGE PANEL
                # -------------------------

                frame:
                    xsize 816
                    ysize 520
                    padding (10, 10)
                    background Solid("#292D37")

                    use oc_chat_panel(
                        selected_chat,
                        chat_height=205,
                        response_height=135
                    )

    # -------------------------
    # SETTINGS OVERLAY
    # -------------------------

    if show_settings and not day_finished:

        use platform_settings()


    # -------------------------
    # DAY TIMER
    # -------------------------

    use day_timer()


# -------------------------
# INCOMING MESSAGE
# -------------------------

screen incoming_message(sender, message):

    vbox:
        spacing 5

        text sender:
            size 18
            color "#60CFFF"

        frame:
            background Solid("#353A46")
            padding (12, 10)

            text message:
                size 22
                color "#FFFFFF"


# -------------------------
# OUTGOING MESSAGE
# -------------------------

screen outgoing_message(message):

    vbox:
        xalign 1.0
        spacing 5

        text "You":
            size 18
            color "#60CFFF"
            xalign 1.0

        frame:
            background Solid("#284862")
            padding (12, 10)

            text message:
                size 22
                color "#E2E8F0"


# -------------------------
# PLATFORM SETTINGS
# -------------------------


screen platform_settings():

    # Darken the application behind settings
    button:
        xfill True
        yfill True
        background Solid("#000000AA")
        action NullAction()

    frame:

        xalign 0.5
        yalign 0.5

        xsize 500

        padding (30, 25)
        background Solid("#303440")

        vbox:

            spacing 15
            xfill True

            text "Settings":
                size 32
                bold True
                color "#60CFFF"

            text "Account: [player_name]":
                size 22
                color "#FFFFFF"

            # Risk statistics

            text "Risk: [risk_score]/100":
                size 20
                color "#FF8585"

            bar:
                value StaticValue(risk_score, 100)
                xfill True
                ysize 12

                left_bar Solid("#FF8585")
                right_bar Solid("#484E5B")

            # Awareness statistics

            text "Awareness: [awareness_score]/100":
                size 20
                color "#60CFFF"

            bar:
                value StaticValue(awareness_score, 100)
                xfill True
                ysize 12

                left_bar Solid("#60CFFF")
                right_bar Solid("#484E5B")

            null height 5

            add Solid("#484E5B"):
                xsize 440
                ysize 2

            # Uninstall button

            textbutton "Uninstall Application":

                xfill True
                padding (15, 12)

                text_size 22
                text_idle_color "#FF8585"
                text_hover_color "#FFFFFF"

                background Solid("#493039")
                hover_background Solid("#75404A")

                action Confirm(
                    "Are you sure you want to uninstall?",
                    [
                        SetVariable("platform_installed", False),
                        SetVariable("show_settings", False),
                        Return("uninstalled")
                    ]
                )

            # Back button

            textbutton "Back":

                xfill True
                padding (15, 12)

                text_size 22
                text_idle_color "#E2E8F0"
                text_hover_color "#FFFFFF"

                background Solid("#404754")
                hover_background Solid("#505A68")

                action SetVariable("show_settings", False)
