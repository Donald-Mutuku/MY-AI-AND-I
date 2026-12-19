# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define L = Character("Luke")


# The game starts here.

label start:

    "You have been staring at an empty bedroom for three hours now."
    "You're tired and consider taking a break."
    "As you rise to leave your seat, you hear the door open. Then footsteps."

label sprites:
    L "Hey Castor!"
    show luke idle
    L "I went shopping today... and for the first time I had a lot of fun."
    L "I don't know, it's not like we did anything special really."
    L "We were just buying stuff for the anniversary tomorrow."

    return