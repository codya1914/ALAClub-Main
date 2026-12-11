# endings.rpy -- Online Connections
# Uses the existing story_engine.rpy and game_state.rpy.

# Maximum number of days. Change this without changing the daily timer.
define oc_max_days = 5

init python:
    def oc_ending_kind():
        talon = oc_has_incident("talon_address")
        sean = oc_has_incident("sean_payment") or oc_has_incident("sean_ssn")
        cody = oc_has_incident("cody_bullied")
        if sum((talon, sean, cody)) > 1:
            return "multiple"
        if talon:
            return "talon"
        if sean:
            return "sean"
        if cody:
            return "cody"
        return "safe"

    def oc_ready_to_finish():
        return (all(oc_route_complete(c) for c in ("talon", "sean", "cody"))
                and oc_friend_topic() is None)

    def oc_ending_summary(contact):
        if not platform_was_installed:
            return "App not installed"
        if contact == "talon":
            if oc_has_incident("talon_address"):
                return "Address exposed; account reported" if "talon_blocked" in oc_flags else "Address exposed"
            if oc_has_incident("talon_refused"):
                return "Address protected"
        elif contact == "sean":
            if oc_has_incident("sean_payment"):
                return "Payment information exposed"
            if oc_has_incident("sean_ssn"):
                return "Social Security number exposed"
            if oc_has_incident("sean_refused"):
                return "Financial information protected"
        elif contact == "cody":
            if oc_has_incident("cody_bullied"):
                if "cody_blocked" in oc_flags:
                    return "Bullying reported; account blocked"
                if oc_nodes["cody"] == "offline_left":
                    return "Bullying encountered; chat ended"
                if "cody_retaliated" in oc_flags:
                    return "Bullying encountered; argument escalated"
                return "Bullying encountered"
            if oc_has_incident("cody_shared"):
                return "Personal feelings shared; story unfinished"
        elif contact == "friend":
            return "Incident topics answered: %d" % len(oc_friend_handled)
        if oc_nodes.get(contact) == "start":
            return "Not explored"
        return "Conversation unfinished"


# ==============================
# Choose the ending
# ==============================

label evaluate_ending:

    $ platform_open = False
    $ show_settings = False
    $ selected_chat = "none"

    if oc_ending_kind() == "multiple":
        jump ending_multiple
    elif oc_ending_kind() == "talon":
        jump ending_talon
    elif oc_ending_kind() == "sean":
        jump ending_sean
    elif oc_ending_kind() == "cody":
        jump ending_cody
    else:
        jump ending_safe


# ==============================
# Ending 1 - The Safe Choice
# ==============================

label ending_safe:

    stop music fadeout 2.0
    scene bedroom_day with fade

    if not platform_was_installed:
        "You decide not to download the platform."
        "You continue your day as you normally would."
    elif not platform_installed:
        "You decide to stop using the platform."
        "The rest of your day is yours again."
    else:
        "Your time on the platform has come to an end."
        "You put the computer away and reflect on your conversations."

    scene black with fade
    centered "{color=#FFFFFF}{size=60}ENDING 1{/size}{/color}"
    centered "{color=#60CFFF}{size=40}The Safe Choice{/size}{/color}"
    centered "{color=#FFFFFF}Nice job, [player_name]!{/color}"

    if not platform_was_installed:
        centered "{color=#FFFFFF}You made your own decision instead of giving in to social pressure.{/color}"
    else:
        centered "{color=#FFFFFF}You finished without a recorded address exposure, financial scam, or bullying incident.{/color}"
        if oc_has_incident("cody_shared"):
            centered "{color=#FFFFFF}You also opened up about personal feelings. Remember that you can set boundaries at any time.{/color}"
        if not all(oc_route_complete(c) for c in ("talon", "sean", "cody")):
            centered "{color=#FFFFFF}Some conversations were left unfinished. Walking away is a valid choice.{/color}"

    centered "{color=#FFFFFF}You are never obligated to use an online platform simply because someone recommends it.{/color}"
    jump ending_conclusion


# ==============================
# Ending 2 - Behind the Mask
# ==============================

label ending_talon:

    stop music fadeout 2.0
    scene black with fade
    centered "{color=#FFFFFF}{size=60}ENDING 2{/size}{/color}"
    centered "{color=#60CFFF}{size=40}Behind the Mask{/size}{/color}"
    call talon_ending_details
    jump ending_conclusion

label talon_ending_details:

    if oc_has_incident("talon_address"):
        centered "{color=#FFFFFF}Talon seemed like someone you could become friends with. But his request for your private address crossed a boundary.{/color}"
        centered "{color=#FFFFFF}You shared your home address. You do not know what he might do with it.{/color}"
        if "talon_blocked" in oc_flags:
            centered "{color=#FFFFFF}You blocked and reported Talon. That was a protective step, but it cannot undo the information already shared.{/color}"
        else:
            centered "{color=#FFFFFF}You can still block and report the account, preserve the messages, and tell someone you trust.{/color}"
        centered "{color=#FFFFFF}Do not meet the person or share more information. If you feel unsafe, get help.{/color}"
    else:
        centered "{color=#FFFFFF}You kept your address private. You do not owe a stranger personal information.{/color}"

    centered "{color=#60CFFF}Remember: Trust does not require giving up your privacy.{/color}"
    return


# ==============================
# Ending 3 - Too Good to Be True
# ==============================

label ending_sean:

    stop music fadeout 2.0
    scene black with fade
    centered "{color=#FFFFFF}{size=60}ENDING 3{/size}{/color}"
    centered "{color=#60CFFF}{size=40}Too Good to Be True{/size}{/color}"
    call sean_ending_details
    jump ending_conclusion

label sean_ending_details:

    if oc_has_incident("sean_payment"):
        centered "{color=#FFFFFF}What looked like an affordable pair of headphones turned out to be a scam.{/color}"
        centered "{color=#FFFFFF}Your payment information was exposed, and an unauthorized transaction appeared in the simulation.{/color}"
        centered "{color=#FFFFFF}Contact your card issuer through an official channel, report the transaction, and secure your account.{/color}"

    if oc_has_incident("sean_ssn"):
        centered "{color=#FFFFFF}The credit card offer was not legitimate. Your Social Security number was exposed.{/color}"
        centered "{color=#FFFFFF}Someone could attempt to misuse your identity. Seek help, consider a credit freeze, and visit IdentityTheft.gov for recovery guidance in the United States.{/color}"

    if "sean_blocked" in oc_flags:
        centered "{color=#FFFFFF}You blocked and reported Sean. This can prevent further contact, but you still need to protect your financial information.{/color}"

    centered "{color=#60CFFF}Remember: Verify the seller or bank independently. Never send sensitive financial information to a stranger through chat.{/color}"
    return


# ==============================
# Ending 4 - Words Have Weight
# ==============================

label ending_cody:

    stop music fadeout 2.0
    scene black with fade
    centered "{color=#FFFFFF}{size=60}ENDING 4{/size}{/color}"
    centered "{color=#60CFFF}{size=40}Words Have Weight{/size}{/color}"
    call cody_ending_details
    jump ending_conclusion

label cody_ending_details:

    centered "{color=#FFFFFF}Cody started out friendly, but the conversation became hurtful.{/color}"

    if oc_has_incident("cody_shared") or "cody_hobby" in oc_flags:
        centered "{color=#FFFFFF}He used things you told him against you. Being open with someone does not give them permission to mistreat you.{/color}"
    else:
        centered "{color=#FFFFFF}Even when you kept your personal information private, Cody still chose to insult you.{/color}"

    if "cody_retaliated" in oc_flags:
        centered "{color=#FFFFFF}You tried responding with insults of your own. It is understandable to feel upset, but continuing the argument can escalate it.{/color}"

    if "cody_blocked" in oc_flags:
        centered "{color=#FFFFFF}You blocked and reported Cody. You chose to protect yourself instead of continuing the conversation.{/color}"
    elif oc_nodes["cody"] == "offline_left":
        centered "{color=#FFFFFF}You ended the conversation. You do not have to prove anything to someone who is insulting you.{/color}"
    else:
        centered "{color=#FFFFFF}You can still stop responding, save evidence if safe, block and report the account, and reach out to someone you trust.{/color}"

    centered "{color=#60CFFF}Remember: Cyberbullying is the responsibility of the person doing it. You deserve to be treated with respect.{/color}"
    return


# ==============================
# Ending 5 - The Digital Footprint
# ==============================

label ending_multiple:

    stop music fadeout 2.0
    scene black with fade
    centered "{color=#FFFFFF}{size=60}ENDING 5{/size}{/color}"
    centered "{color=#60CFFF}{size=40}The Digital Footprint{/size}{/color}"
    centered "{color=#FFFFFF}What began as a simple social app became a series of unexpected experiences.{/color}"

    if oc_has_incident("talon_address"):
        call talon_ending_details
    if oc_has_incident("sean_payment") or oc_has_incident("sean_ssn"):
        call sean_ending_details
    if oc_has_incident("cody_bullied"):
        call cody_ending_details

    centered "{color=#FFFFFF}Different online threats can overlap. You can take steps to protect yourself even after something has gone wrong.{/color}"
    jump ending_conclusion


# ==============================
# Shared reflection and statistics
# ==============================

label ending_conclusion:

    if oc_friend_handled:
        centered "{color=#FFFFFF}You had opportunities to talk with [friend_name] about what happened. You can always choose to reach out for help, even after leaving the app.{/color}"
    elif platform_was_installed and oc_ending_kind() != "safe":
        centered "{color=#FFFFFF}You do not have to handle these experiences alone. A trusted friend or adult can help you decide what to do next.{/color}"

    call final_statistics
    centered "{color=#FFFFFF}Thank you for playing Online Connections.{/color}"
    return

label final_statistics:

    call screen final_statistics_screen
    return


screen final_statistics_screen():

    modal True
    add Solid("#000000")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 950
        padding (30, 25)
        background Solid("#252832")

        vbox:
            spacing 14
            xfill True

            text "Online Connections":
                size 36
                bold True
                color "#60CFFF"
                xalign 0.5

            text "Your Online Safety Report":
                size 26
                color "#FFFFFF"
                xalign 0.5

            viewport:
                xfill True
                ysize 560
                mousewheel True
                draggable True
                scrollbars "vertical"
                vscrollbar_xsize 10
                vscrollbar_base_bar Solid("#22252D")
                vscrollbar_thumb Solid("#60748A")
                vscrollbar_unscrollable "hide"

                vbox:
                    xfill True
                    spacing 12

                    text ("Player: " + player_name + "    |    Day reached: " + str(day_number)):
                        size 22
                        color "#FFFFFF"
                        substitute False

                    hbox:
                        spacing 25
                        vbox:
                            xsize 400
                            spacing 5
                            text "Risk: [risk_score]/100" size 22 color "#FF8585"
                            bar:
                                value StaticValue(risk_score, 100)
                                xfill True
                                ysize 12
                                left_bar Solid("#FF8585")
                                right_bar Solid("#484E5B")
                        vbox:
                            xsize 400
                            spacing 5
                            text "Awareness: [awareness_score]/100" size 22 color "#90EE90"
                            bar:
                                value StaticValue(awareness_score, 100)
                                xfill True
                                ysize 12
                                left_bar Solid("#90EE90")
                                right_bar Solid("#484E5B")

                    text "Tracked chat decisions" size 26 color "#60CFFF" bold True
                    text "Total: [choices_made]    Safe: [safe_choices]    Risky: [risky_choices]" size 22 color "#FFFFFF"
                    $ neutral_choices = max(0, choices_made - safe_choices - risky_choices)
                    text "Neutral: [neutral_choices]" size 20 color "#B4B8C4"

                    text "Character outcomes" size 26 color "#60CFFF" bold True

                    for contact in ("talon", "sean", "cody", "friend"):
                        frame:
                            xfill True
                            padding (10, 8)
                            background Solid("#303440")
                            vbox:
                                spacing 4
                                hbox:
                                    spacing 15
                                    text oc_name(contact):
                                        size 22
                                        color "#60CFFF"
                                        substitute False
                                    if platform_was_installed:
                                        text ("Trust: %d/100" % oc_trust(contact)):
                                            size 19
                                            color "#ADC8F0"
                                text oc_ending_summary(contact):
                                    size 20
                                    color "#FFFFFF"
                                    substitute False

                    text "Trust is not the same as safety. Learning from an experience and seeking support matters." size 19 color "#B4B8C4"

            textbutton "Continue":
                xalign 0.5
                text_size 24
                text_idle_color "#60CFFF"
                text_hover_color "#FFFFFF"
                background Solid("#354D63")
                hover_background Solid("#456581")
                padding (25, 12)
                action Return()
