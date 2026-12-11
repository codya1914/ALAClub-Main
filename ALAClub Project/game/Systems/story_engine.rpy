# Online Connections -- branching chats and response-area UI.
# Requires existing defaults: player_name, friend_name, risk_score,
# awareness_score, talon_trust. Keep those in game_state.rpy.
# Install alongside talon.rpy, sean.rpy, cody.rpy and friend.rpy.

# New saveable state. 'mike' and 'friend' both refer to the named friend.
default oc_nodes = {"talon": "start", "sean": "start", "cody": "start"}
default oc_history = {"talon": (), "sean": (), "cody": (), "friend": ()}
default oc_other_trust = {"sean": 0, "cody": 0, "friend": 50}
default oc_incidents = ()
default oc_friend_handled = ()
default oc_friend_intro_done = False
default oc_flags = ()

init -2 python:
    # Each option: (response, destination, risk, awareness, trust, events, flag).
    # Trust represents the player's perceived trust in the selected contact.
    def oc_option(text, next_node, risk=0, awareness=0, trust=0, events=(), flag=None):
        return (text, next_node, risk, awareness, trust, events, flag)

    # Each node holds incoming messages and the available player choices.
    def oc_node(messages, *choices):
        return (messages, choices)

init 10 python:
    oc_stories = {"talon": oc_talon, "sean": oc_sean, "cody": oc_cody}

    # ---------- Shared story engine ----------
    def oc_contact_id(contact):
        contact = str(contact).lower()
        return "friend" if contact in ("mike", "friend") else contact

    def oc_name(contact):
        contact = oc_contact_id(contact)
        if contact == "friend":
            return friend_name
        if contact == "player":
            return player_name
        if contact == "system":
            return "System"
        return contact.capitalize()

    def oc_clamp(value):
        return max(0, min(100, value))

    def oc_trust(contact):
        contact = oc_contact_id(contact)
        if contact == "talon":
            return talon_trust
        return oc_other_trust.get(contact, 0)

    def oc_change_stats(contact, risk, awareness, trust):
        global risk_score, awareness_score, talon_trust
        risk_score = oc_clamp(risk_score + risk)
        awareness_score = oc_clamp(awareness_score + awareness)
        if contact == "talon":
            talon_trust = oc_clamp(talon_trust + trust)
        else:
            oc_other_trust[contact] = oc_clamp(oc_other_trust.get(contact, 0) + trust)

    def oc_record_events(events):
        global oc_incidents
        for event in events:
            if event not in oc_incidents:
                oc_incidents += (event,)

    def oc_has_incident(event):
        return event in oc_incidents

    def oc_friend_topic():
        # Address actual harm before less urgent disclosures.
        priority = ("talon_address", "sean_payment", "sean_ssn", "cody_bullied", "cody_shared", "talon_refused", "sean_refused")
        for event in priority:
            if event in oc_incidents and event not in oc_friend_handled:
                return event
        if not oc_friend_intro_done:
            return "intro"
        return None

    def oc_friend_unread():
        return sum(1 for event in oc_incidents if event not in oc_friend_handled)

    def oc_current_node(contact):
        return oc_stories[contact][oc_nodes[contact]]

    def oc_is_offline(contact):
        contact = oc_contact_id(contact)
        return contact in oc_stories and (not oc_current_node(contact)[1] or oc_nodes[contact] in ("angry", "shared", "payment_scam", "ssn_scam"))

    def oc_route_complete(contact):
        contact = oc_contact_id(contact)
        return contact in oc_stories and not oc_current_node(contact)[1]

    def oc_incoming(contact):
        contact = oc_contact_id(contact)
        if contact == "friend":
            topic = oc_friend_topic()
            if topic is None:
                return ()
            return (("friend", oc_friend_data[topic][0]),)
        if contact not in oc_stories:
            return ()
        raw = oc_current_node(contact)[0]
        # Cody weaponizes ONLY information that the player chose to share.
        if contact == "cody" and oc_nodes[contact] == "bully":
            insults = ()
            if "cody_hobby" in oc_flags:
                insults += ("You really spend your free time drawing? That's embarrassing.",)
            if "cody_insecurity" in oc_flags:
                insults += ("No wonder you get nervous presenting. You can't even handle a conversation.",)
            if "cody_feelings" in oc_flags:
                insults += ("You said you feel left out. I can see why.",)
            if not insults:
                insults = ("You're so boring. You won't even answer a simple question.",)
            raw = insults + raw
        return tuple(("system", m[1:]) if m.startswith("@") else (contact, m) for m in raw)

    def oc_messages(contact):
        contact = oc_contact_id(contact)
        return oc_history.get(contact, ()) + oc_incoming(contact)

    def oc_friend_options(topic):
        options = oc_friend_data[topic][1]
        if topic == "cody_bullied" and "cody_retaliated" not in oc_flags:
            options = (options[0],
                ("I don't know how to deal with the insults.", "You can stop replying. You do not have to defend yourself against every insult. Save evidence and consider reporting the account.", -3, 7, 8),
                options[2])
        return options

    def oc_responses(contact):
        contact = oc_contact_id(contact)
        if contact == "friend":
            topic = oc_friend_topic()
            if topic is None:
                return ()
            return tuple(option[0] for option in oc_friend_options(topic))
        if contact in oc_stories:
            return tuple(option[0] for option in oc_current_node(contact)[1])
        return ()

    def oc_view_key(contact):
        contact = oc_contact_id(contact)
        if contact == "friend":
            return oc_friend_topic() or "caught_up"
        return oc_nodes.get(contact, "none")

    def oc_choose(contact, index):
        global oc_friend_intro_done, oc_friend_handled, oc_flags
        global talon_progress, talon_story_complete, personal_info_shared

        contact = oc_contact_id(contact)
        responses = oc_responses(contact)
        if index < 0 or index >= len(responses):
            return

        oc_history[contact] += oc_incoming(contact) + (("player", responses[index]),)

        if contact == "friend":
            topic = oc_friend_topic()
            _, reply, risk, awareness, trust = oc_friend_options(topic)[index]
            oc_history[contact] += (("friend", reply),)
            if topic == "intro":
                oc_friend_intro_done = True
            else:
                oc_friend_handled += (topic,)
            oc_change_stats(contact, risk, awareness, trust)
            record_choice("safe" if awareness > 0 or risk < 0 else "neutral")
        else:
            _, next_node, risk, awareness, trust, events, flag = oc_current_node(contact)[1][index]
            if flag and flag not in oc_flags:
                oc_flags += (flag,)
            oc_record_events(events)
            oc_change_stats(contact, risk, awareness, trust)
            oc_nodes[contact] = next_node

            if "cody_bullied" in events:
                record_choice("neutral")
            elif risk > 0:
                record_choice("risky")
            elif awareness > 0 or risk < 0:
                record_choice("safe")
            else:
                record_choice("neutral")

            if contact == "talon":
                talon_progress += 1
                if "talon_address" in events:
                    personal_info_shared = True
                talon_story_complete = oc_route_complete("talon")

# ---------- Drop-in chat and response area ----------
# Place `use oc_chat_panel(selected_chat)` inside the existing chat area.
# The optional heights can be adjusted to fit the existing window.
screen oc_chat_panel(contact, chat_height=300, response_height=220):
    $ contact_id = oc_contact_id(contact)
    if contact_id in ("talon", "sean", "cody", "friend"):
        vbox:
            xfill True
            spacing 10

            hbox:
                spacing 15
                text oc_name(contact_id) size 26 color "#FFFFFF"
                if oc_is_offline(contact_id):
                    text "Offline" size 20 color "#B4B8C4" yalign 0.5
                else:
                    text "Online" size 20 color "#8DE0A4" yalign 0.5

            viewport:
                id ("oc_history_" + contact_id)
                xfill True
                ysize chat_height
                mousewheel True
                draggable True
                scrollbars "vertical"
                yinitial 0.0

                vbox:
                    xfill True
                    spacing 12
                    for speaker, message in oc_messages(contact_id):
                        frame:
                            xfill True
                            padding (12, 9)
                            if speaker == "player":
                                background Solid("#244563")
                            elif speaker == "system":
                                background Solid("#3D3743")
                            else:
                                background Solid("#2C3443")
                            vbox:
                                spacing 4
                                text oc_name(speaker) size 18 color "#ADC8F0" substitute False
                                text message size 21 color "#FFFFFF" substitute False

            # All three stats remain visible even after a contact goes offline.
            frame:
                xfill True
                padding (12, 10)
                background Solid("#202631")
                hbox:
                    spacing 10
                    use oc_stat("Risk", risk_score, "#FF8585")
                    use oc_stat("Awareness", awareness_score, "#90EE90")
                    use oc_stat("Trust", oc_trust(contact_id), "#60CFFF")

            if oc_responses(contact_id):
                if oc_is_offline(contact_id):
                    text "Choose your next action:" color "#C6CFDD" size 18
                else:
                    text "Choose your response:" color "#C6CFDD" size 18
                viewport:
                    id ("oc_options_" + contact_id + "_" + oc_view_key(contact_id))
                    xfill True
                    ysize response_height
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        xfill True
                        spacing 8
                        for index, response in enumerate(oc_responses(contact_id)):
                            textbutton response:
                                xfill True
                                padding (12, 10)
                                background Solid("#344861")
                                hover_background Solid("#486687")
                                text_color "#FFFFFF"
                                text_hover_color "#FFFFFF"
                                text_size 20
                                action Function(oc_choose, contact_id, index)
            elif contact_id == "friend":
                text "You're all caught up. New conversations appear as you make decisions." color "#C6CFDD" size 20
            else:
                text "This conversation has ended." color "#C6CFDD" size 20
    else:
        text "Select a contact to start a conversation." color "#FFFFFF" size 24

# Custom colors only for the chat scrollbars.
style oc_chat_vscrollbar is vscrollbar:
    xsize 10
    base_bar Solid("#22252D")
    thumb Solid("#60748A")
    hover_thumb Solid("#86A5BF")
    thumb_shadow None
    top_gutter 0
    bottom_gutter 0
    unscrollable "hide"

screen oc_stat(stat_name, stat_value, stat_color):
    vbox:
        xsize 245
        spacing 5
        text (stat_name + ": " + str(stat_value) + "/100"):
            size 18
            color stat_color
        bar:
            value StaticValue(stat_value, 100)
            xfill True
            ysize 8
            left_bar Solid(stat_color)
            right_bar Solid("#484E5B")
            left_gutter 0
            right_gutter 0
            thumb None
            thumb_shadow None
