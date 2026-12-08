
# game_state.rpy


# -------------------------
# Player / Story Information
# -------------------------

default player_name = "Player"
default friend_name = "Mike"

default day_number = 1
default time_of_day = "morning"


# -------------------------
# Platform Information
# -------------------------

default platform_installed = False
default platform_was_installed = False
default platform_open = False

default current_page = "home"
default selected_chat = "none"

default show_settings = False


# -------------------------
# Talon Story
# -------------------------

default talon_progress = 0
default talon_trust = 25

default talon_story_complete = False
default personal_info_shared = False


# -------------------------
# Game Statistics
# -------------------------

default risk_score = 0
default awareness_score = 50

default choices_made = 0
default safe_choices = 0
default risky_choices = 0


# -------------------------
# Statistical Functions
# -------------------------

init python:

    def change_risk(amount):
        store.risk_score += amount

        if store.risk_score > 100:
            store.risk_score = 100

        if store.risk_score < 0:
            store.risk_score = 0


    def change_awareness(amount):
        store.awareness_score += amount

        if store.awareness_score > 100:
            store.awareness_score = 100

        if store.awareness_score < 0:
            store.awareness_score = 0


    def change_talon_trust(amount):
        store.talon_trust += amount

        if store.talon_trust > 100:
            store.talon_trust = 100

        if store.talon_trust < 0:
            store.talon_trust = 0


    def record_choice(choice_type):

        store.choices_made += 1

        if choice_type == "safe":
            store.safe_choices += 1

        elif choice_type == "risky":
            store.risky_choices += 1
