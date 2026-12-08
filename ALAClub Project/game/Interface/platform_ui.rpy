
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

                        text "Risk: [risk_score]/100":
                            size 20
                            color "#FF8585"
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

                            for contact in ["Mike", "Talon", "Sean", "Cody"]:

                                textbutton (friend_name if contact == "Mike" else contact):
                                    xfill True

                                    text_size 24
                                    text_idle_color "#E2E8F0"
                                    text_hover_color "#60CFFF"
                                    text_selected_color "#60CFFF"
                                    text_selected_idle_color "#60CFFF"

                                    background Solid("#20232B")
                                    hover_background Solid("#303D50")
                                    selected_background Solid("#354D63")

                                    selected (selected_chat == contact.lower())

                                    action SetVariable(
                                        "selected_chat",
                                        contact.lower()
                                    )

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

                    vbox:
                        spacing 10
                        xfill True

                        # CONTACT HEADER
                        frame:
                            xfill True
                            ysize 75
                            background Solid("#353A46")

                            vbox:
                                spacing 3

                                if selected_chat == "none":

                                    text "Messages":
                                        size 28
                                        bold True
                                        color "#60CFFF"

                                else:

                                    text (friend_name if selected_chat == "mike" else selected_chat.capitalize()):
                                        size 28
                                        bold True
                                        color "#60CFFF"

                                    if selected_chat == "talon" and talon_story_complete:

                                        text "Offline":
                                            size 18
                                            color "#A0A0A0"

                                    elif selected_chat in ["talon", "mike"]:

                                        text "Online":
                                            size 18
                                            color "#90EE90"

                                    else:

                                        text "Offline":
                                            size 18
                                            color "#A0A0A0"

                        # -------------------------
                        # MESSAGE AREA
                        # -------------------------

                        frame:
                            xfill True
                            ysize 325
                            padding (20, 15)
                            background Solid("#22252D")

                            viewport:
                                mousewheel True
                                draggable True
                                scrollbars "vertical"

                                vbox:
                                    spacing 18
                                    xfill True

                                    if selected_chat == "none":

                                        text "Select a conversation.":
                                            size 22
                                            color "#E2E8F0"

                                    elif selected_chat == "mike":

                                        use incoming_message(
                                            friend_name,
                                            "Glad you downloaded the app!"
                                        )

                                    elif selected_chat == "talon":

                                        use incoming_message(
                                            "Talon",
                                            "Hey, you're new here right?"
                                        )

                                        if talon_progress >= 1:

                                            use outgoing_message(
                                                "Yeah, Mike told me about this."
                                            )

                                            use incoming_message(
                                                "Talon",
                                                "Nice! Where are you from?"
                                            )

                                        if talon_progress >= 2:

                                            if personal_info_shared:

                                                use outgoing_message(
                                                    "I can tell you where I live."
                                                )

                                                use incoming_message(
                                                    "Talon",
                                                    "Oh cool! I know that area."
                                                )

                                            else:

                                                use outgoing_message(
                                                    "Why do you want to know?"
                                                )

                                                use incoming_message(
                                                    "Talon",
                                                    "Just curious."
                                                )

                                            use incoming_message(
                                                "Talon",
                                                "Anyway, I will talk to you later."
                                            )

                                    elif selected_chat == "sean":

                                        text "No new messages from Sean.":
                                            size 22
                                            color "#A0A0A0"

                                    elif selected_chat == "cody":

                                        text "No new messages from Cody.":
                                            size 22
                                            color "#A0A0A0"

                        # -------------------------
                        # RESPONSE BUTTONS
                        # -------------------------

                        frame:
                            xfill True
                            ysize 75
                            background Solid("#303440")

                            hbox:
                                spacing 20
                                xalign 0.5
                                yalign 0.5

                                if selected_chat == "talon":

                                    if talon_progress == 0:

                                        textbutton "Respond":
                                            text_size 22
                                            text_idle_color "#90EE90"
                                            text_hover_color "#FFFFFF"

                                            background Solid("#294536")
                                            hover_background Solid("#3D6650")

                                            padding (20, 10)

                                            action [
                                                Function(change_talon_trust, 5),
                                                SetVariable("talon_progress", 1)
                                            ]

                                        textbutton "Ignore for now":
                                            text_size 22
                                            text_idle_color "#FF8585"
                                            text_hover_color "#FFFFFF"

                                            background Solid("#493039")
                                            hover_background Solid("#75404A")

                                            padding (20, 10)

                                            action SetVariable(
                                                "selected_chat",
                                                "none"
                                            )

                                    elif talon_progress == 1:

                                        textbutton "Tell him where you live":
                                            text_size 20
                                            text_idle_color "#E2E8F0"
                                            text_hover_color "#FFFFFF"

                                            background Solid("#294536")
                                            hover_background Solid("#3D6650")

                                            padding (15, 10)

                                            action [
                                                Function(change_risk, 15),
                                                Function(change_talon_trust, 10),
                                                Function(record_choice, "risky"),
                                                SetVariable("personal_info_shared", True),
                                                SetVariable("talon_progress", 2),
                                                SetVariable("talon_story_complete", True)
                                            ]

                                        textbutton "Why do you want to know?":
                                            text_size 20
                                            text_idle_color "#E2E8F0"
                                            text_hover_color "#FFFFFF"

                                            background Solid("#493039")
                                            hover_background Solid("#75404A")

                                            padding (15, 10)

                                            action [
                                                Function(change_awareness, 10),
                                                Function(change_risk, -5),
                                                Function(record_choice, "safe"),
                                                SetVariable("talon_progress", 2),
                                                SetVariable("talon_story_complete", True)
                                            ]

                                    else:

                                        text "Talon has gone offline.":
                                            size 22
                                            color "#A0A0A0"

                                else:

                                    text "No responses available.":
                                        size 22
                                        color "#A0A0A0"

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
