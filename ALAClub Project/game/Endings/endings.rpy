
# endings.rpy


# ==============================
# Ending 1 - Safe Ending
# ==============================

label ending_safe:

    stop music fadeout 2.0

    scene bedroom_day with fade

    if day_number == 1 and not platform_was_installed:

        "You decide not to download the platform."

    else:

        "You decide to stop using the platform."

    "You continue your day as you normally would."

    "Sometimes, the best decision is knowing when to walk away."

    scene black with fade

    centered "{color=#FFFFFF}{size=60}ENDING 1{/size}{/color}"

    centered "{color=#60CFFF}{size=40}The Safe Choice{/size}{/color}"

    centered "{color=#FFFFFF}Nice job, [player_name]!{/color}"

    centered "{color=#FFFFFF}You made your own decision instead of giving in to social pressure.{/color}"

    centered "{color=#FFFFFF}You are never obligated to use an online platform simply because someone recommends it.{/color}"

    call final_statistics

    centered "{color=#FFFFFF}Thank you for playing Online Connections.{/color}"

    return


# ==============================
# Ending 2 - Behind the Mask
# ==============================

label ending_talon:

    stop music fadeout 2.0

    scene black with fade

    centered "{color=#FFFFFF}{size=60}ENDING 2{/size}{/color}"

    centered "{color=#60CFFF}{size=40}Behind the Mask{/size}{/color}"

    if personal_info_shared:

        centered "{color=#FFFFFF}Not everyone online has good intentions.{/color}"

        centered "{color=#FFFFFF}Talon collected your personal information.{/color}"

        centered "{color=#FFFFFF}Although Talon did not use your information, he now knows something private about you.{/color}"

        centered "{color=#FFFFFF}Once information is shared online, it can be difficult to take back.{/color}"

    else:

        centered "{color=#FFFFFF}Nice job, [player_name]!{/color}"

        centered "{color=#FFFFFF}You recognized the importance of protecting your personal information.{/color}"

        centered "{color=#FFFFFF}You can make friends online without sharing private details about yourself.{/color}"

    centered "{color=#FFFFFF}Remember: Trust does not require giving up your privacy.{/color}"

    call final_statistics

    centered "{color=#FFFFFF}Thank you for playing Online Connections.{/color}"

    return


# ==============================
# Final Statistics
# ==============================

label final_statistics:

    call screen final_statistics_screen

    return


screen final_statistics_screen():

    modal True

    add Solid("#000000")

    frame:

        xalign 0.5
        yalign 0.5

        xsize 650

        padding (35, 30)
        background Solid("#252832")

        vbox:

            spacing 20
            xfill True

            text "Final Statistics":
                size 38
                bold True
                color "#60CFFF"
                xalign 0.5

            text "Player: [player_name]":
                size 24
                color "#FFFFFF"

            text "Days Played: [day_number]":
                size 22
                color "#FFFFFF"

            # Risk

            text "Risk: [risk_score]/100":
                size 22
                color "#FF8585"

            bar:
                value StaticValue(risk_score, 100)
                xfill True
                ysize 12
                left_bar Solid("#FF8585")
                right_bar Solid("#484E5B")

            # Awareness

            text "Awareness: [awareness_score]/100":
                size 22
                color "#60CFFF"

            bar:
                value StaticValue(awareness_score, 100)
                xfill True
                ysize 12
                left_bar Solid("#60CFFF")
                right_bar Solid("#484E5B")

            # Decisions

            text "Total Tracked Decisions: [choices_made]":
                size 22
                color "#FFFFFF"

            text "Safe Decisions: [safe_choices]":
                size 22
                color "#90EE90"

            text "Risky Decisions: [risky_choices]":
                size 22
                color "#FF8585"

            null height 10

            textbutton "Continue":

                xalign 0.5

                text_size 24
                text_idle_color "#60CFFF"
                text_hover_color "#FFFFFF"

                background Solid("#354D63")
                hover_background Solid("#456581")

                padding (25, 12)

                action Return()
