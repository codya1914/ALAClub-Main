init -1 python:
    # ---------- FRIEND: incident-dependent conversation ----------
    # Friend prompts never claim to know something that the player hasn't told them.
    # Each option: (player response, friend's reply, risk, awareness, trust).
    # One conversation per incident avoids repeatedly farming stats.
    oc_friend_data = {
        "intro": ("Hey! How are you liking the app so far?", (
            ("It's been interesting. I'm still figuring it out.", "Take your time. You don't have to trust somebody just because they're friendly.", 0, 3, 5),
            ("I'm being careful about who I talk to.", "Good idea. You can always message me if something feels weird.", 0, 5, 5),
        )),
        "talon_address": ("Hey! How are things going? Anything you want to talk about?", (
            ("I gave Talon my home address. Now I'm worried.", "Thanks for telling me. Don't meet him or send more information. Tell someone you trust, preserve the messages, and report the account. If you feel unsafe, get help right away.", -4, 10, 10),
            ("Someone asked for my address. I don't know what to do.", "You don't owe anybody your address. If you already shared it, let someone you trust know and report the account.", 0, 7, 5),
            ("I'm not ready to talk about it.", "That's okay. I'm here whenever you want to talk.", 0, 0, 0),
        )),
        "talon_refused": ("Have you met anybody interesting on here?", (
            ("Talon kept asking for my address, but I refused.", "You set a good boundary. Getting angry at you for saying no is a warning sign. You can block and report him.", 0, 7, 8),
            ("Someone got mad because I wouldn't meet them.", "You don't owe anybody a meeting. A real friend should respect your decision.", 0, 5, 5),
            ("Nothing I want to talk about right now.", "No problem. I'm around if you need me.", 0, 0, 0),
        )),
        "sean_payment": ("Hey, checking in. Everything going alright?", (
            ("Sean got my card information. I think I was scammed.", "Contact your card issuer using its official number, report the unauthorized transaction, and secure the account. We can figure out the next steps together.", -5, 12, 10),
            ("I might have made a bad online purchase.", "Don't send any more money or card details. Check the account through the official app or contact the card issuer.", 0, 7, 5),
            ("I'm not ready to explain.", "That's okay. If money is involved, getting help quickly can matter. I'm here.", 0, 0, 0),
        )),
        "sean_ssn": ("How's your day going? Want to talk?", (
            ("I gave Sean my Social Security number.", "That's serious, but there are steps you can take. Tell someone you trust, visit IdentityTheft.gov, and consider freezing your credit with all three major bureaus.", -5, 12, 10),
            ("Someone offered me a credit card and asked for personal information.", "You should verify offers directly through the bank. Never send an SSN through an unsolicited chat. If you've shared it, get help protecting your identity.", 0, 8, 5),
            ("I don't want to talk about it yet.", "Okay. You can still get help, even if you're not ready to tell me the details.", 0, 0, 0),
        )),
        "sean_refused": ("Find anything interesting online today?", (
            ("Sean wanted my card details and then my SSN. I refused.", "Good catch. Legitimate payment and credit applications use verified, secure channels. You don't need to share those details with a stranger.", 0, 8, 8),
            ("I turned down an offer that felt suspicious.", "Trusting your instincts is a good start. Verify the seller or bank independently.", 0, 5, 5),
            ("Not really.", "Fair enough. Talk to you later.", 0, 0, 0),
        )),
        "cody_shared": ("How have your conversations been going?", (
            ("I told Cody about some things I'm insecure about.", "It's normal to want to open up. Take your time building trust, and remember you can stop sharing whenever you want.", 0, 6, 8),
            ("I think I may have opened up too quickly.", "You can set a boundary now. Sharing something personal never gives someone permission to mistreat you.", 0, 5, 5),
            ("I'm keeping that conversation private.", "That's fine. You get to choose what you tell me too.", 0, 0, 0),
        )),
        "cody_bullied": ("Hey. If something on the app has been bothering you, I'm happy to listen.", (
            ("Cody started insulting me and wouldn't stop.", "That is not okay. Save evidence if it's safe, block and report the account, and reach out to someone you trust. You don't have to handle it alone.", -4, 10, 10),
            ("I started arguing with someone who was being mean.", "It makes sense to feel upset. You can stop replying now; you don't have to win the argument. Blocking and reporting may help.", -3, 7, 8),
            ("I don't feel like talking about it.", "That's okay. You deserve respect, and I'm here if you need support.", 0, 0, 0),
        )),
    }
