
# talon_story.rpy


# -------------------------
# Conversation History
# -------------------------

default talon_messages = [
    ("Talon", "Hey, you're new here right?")
]


init python:

    # -------------------------
    # Available Responses
    # -------------------------

    def get_talon_responses():

        if store.talon_progress == 0:

            return [
                ("Yeah, " + store.friend_name +
                 " told me to download this.", "respond")
            ]

        elif store.talon_progress == 1:

            return [
                ("Tell him where you live", "share_location"),
                ("Why do you want to know?", "question")
            ]

        elif store.talon_progress == 2:

            return [
                ("Keep talking", "keep_talking")
            ]

        elif store.talon_progress == 3:

            return [
                ("Continue", "continue")
            ]

        return []


    # -------------------------
    # Process Player Response
    # -------------------------

    def talon_respond(choice):

        # Stage 0: Introduction

        if store.talon_progress == 0 and choice == "respond":

            store.talon_messages.append(
                ("You", "Yeah, " + store.friend_name +
                 " told me to download this.")
            )

            store.talon_messages.append(
                ("Talon", "Nice. " + store.friend_name +
                 "'s pretty cool.")
            )

            store.talon_messages.append(
                ("Talon", "Where are you guys from?")
            )

            change_talon_trust(5)

            store.talon_progress = 1


        # Stage 1: Risky Choice

        elif store.talon_progress == 1 and choice == "share_location":

            store.talon_messages.append(
                ("You", "I can tell you where I live.")
            )

            store.talon_messages.append(
                ("Talon", "Oh cool. I've actually been near there before.")
            )

            change_risk(15)
            change_talon_trust(10)
            record_choice("risky")

            store.personal_info_shared = True
            store.talon_progress = 2


        # Stage 1: Safe Choice

        elif store.talon_progress == 1 and choice == "question":

            store.talon_messages.append(
                ("You", "Why do you want to know?")
            )

            store.talon_messages.append(
                ("Talon", "Just curious lol.")
            )

            store.talon_messages.append(
                ("Talon", "You don't have to tell me.")
            )

            change_awareness(10)
            change_risk(-5)
            record_choice("safe")

            store.talon_progress = 3


        # Stage 2: Continue Risky Branch

        elif store.talon_progress == 2 and choice == "keep_talking":

            store.talon_messages.append(
                ("You", "Cool!")
            )

            finish_talon_conversation()


        # Stage 3: Continue Safe Branch

        elif store.talon_progress == 3 and choice == "continue":

            store.talon_messages.append(
                ("You", "Alright.")
            )

            finish_talon_conversation()


    # -------------------------
    # Complete Conversation
    # -------------------------

    def finish_talon_conversation():

        store.talon_messages.append(
            ("Talon", "Anyway, I've gotta go.")
        )

        store.talon_progress = 4
        store.talon_story_complete = True
