# Ending 1 - Safe Ending

label ending_safe:

    stop music fadeout 2.0

    scene bg bedroom with fade

    narrator "You decide not to download the platform."

    narrator "You continue your day as you normally would."

    narrator "Sometimes, the best decision is knowing when to walk away."

    scene black with fade

    centered "{color=#FFFFFF}{size=60}ENDING 1{/size}{/color}"

    centered "{color=#FFFFFF}{size=40}The Safe Choice{/size}"

    centered "{color=#FFFFFF}Nice job, [player_name]!"

    centered "{color=#FFFFFF}You made your own decision instead of giving in to social pressure."

    centered "{color=#FFFFFF}You are never obligated to join an online platform simply because someone recommends it."

    centered "{color=#FFFFFF}Thank you for playing Online Connections."

    return

# Ending 2 - Behind the Mask

label ending_talon:

    scene black with fade

    centered "{size=50}ENDING 2{/size}"

    centered "{size=40}Behind the Mask{/size}"

    if talon_information_shared:

        centered "Not everyone online has good intentions."

        centered "Talon collected your personal information."

        centered "Although Talon did not use your information, he now knows something private about you."

        centered "Once information is shared online, it can be difficult to take back."

    else:

        centered "Nice job, [player_name]!"

        centered "You recognized the importance of protecting your personal information."

        centered "You can make friends online without sharing private details about yourself."

    centered "Remember: Trust does not require giving up your privacy."

    centered "Thank you for playing Online Connections."

    return