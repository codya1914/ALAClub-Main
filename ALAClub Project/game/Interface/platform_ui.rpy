screen online_connections():

    default selected_contact = "Talon"

    # Room background
    add "images/backgrounds/computer_day.png"

    # Slightly darken the room
    add Solid("#00000055")

    modal True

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

                    text "Morning":
                        size 24
                        bold True
                        color "#FFD580"
                        xalign 0.98
                        yalign 0.5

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

                            for contact in ["Talon", "Sean", "Cody"]:

                                textbutton contact:
                                    xfill True

                                    text_size 24
                                    text_idle_color "#E2E8F0"
                                    text_hover_color "#60CFFF"
                                    text_selected_color "#60CFFF"
                                    text_selected_idle_color "#60CFFF"

                                    background Solid("#20232B")
                                    hover_background Solid("#303D50")
                                    selected_background Solid("#354D63")

                                    selected (selected_contact == contact)

                                    action SetScreenVariable(
                                        "selected_contact",
                                        contact
                                    )

                        # Close application button
                        textbutton "Close App":
                            xalign 0.5
                            yalign 1.0

                            text_size 22
                            text_idle_color "#FF8585"
                            text_hover_color "#FFFFFF"

                            action Return()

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

                        # Contact header
                        frame:
                            xfill True
                            ysize 75
                            background Solid("#353A46")

                            vbox:
                                spacing 3

                                text "[selected_contact]":
                                    size 28
                                    bold True
                                    color "#60CFFF"

                                text "Online":
                                    size 18
                                    color "#90EE90"

                        # -------------------------
                        # MESSAGE AREA
                        # -------------------------

                        frame:
                            xfill True
                            ysize 325
                            padding (20, 15)
                            background Solid("#22252D")

                            vbox:
                                spacing 18
                                xfill True

                                # Incoming message
                                vbox:
                                    spacing 5

                                    text "[selected_contact]":
                                        size 18
                                        color "#60CFFF"

                                    frame:
                                        background Solid("#353A46")
                                        padding (12, 10)

                                        text "Hey, are you there?":
                                            size 22
                                            color "#FFFFFF"

                                # Player message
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

                                        text "Yeah, what's up?":
                                            size 22
                                            color "#E2E8F0"

                                # Incoming message
                                vbox:
                                    spacing 5

                                    text "[selected_contact]":
                                        size 18
                                        color "#60CFFF"

                                    frame:
                                        background Solid("#353A46")
                                        padding (12, 10)

                                        text "Just wanted to talk for a little bit.":
                                            size 22
                                            color "#FFFFFF"

                        # -------------------------
                        # RESPONSE BUTTONS
                        # -------------------------

                        frame:
                            xfill True
                            ysize 75
                            background Solid("#303440")

                            hbox:
                                spacing 30
                                xalign 0.5
                                yalign 0.5

                                textbutton "Respond":
                                    text_size 24
                                    text_idle_color "#90EE90"
                                    text_hover_color "#FFFFFF"

                                    background Solid("#294536")
                                    hover_background Solid("#3D6650")

                                    padding (20, 10)

                                    action NullAction()

                                textbutton "Ignore":
                                    text_size 24
                                    text_idle_color "#FF8585"
                                    text_hover_color "#FFFFFF"

                                    background Solid("#493039")
                                    hover_background Solid("#75404A")

                                    padding (20, 10)

                                    action NullAction()