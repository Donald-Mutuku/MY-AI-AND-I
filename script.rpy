define L = Character("Luke")
define U = Character("???")
define S = Character("Supervisor")
define Y = Character("You")
default patience_meter = 4

default pie_attempts = 0


# this is a global function that i use to check Luke's patience throughout the game
# depending on how you respond and what the context is, you either end up going smoothly along with Luke
# or getting thrown to a context-dependent game over screen
label patience(amount, context="standard"):
    # updates the patience meter by adding the given amount, which could be negative
    $ patience_meter += amount
    if patience_meter <= 0:
        jump game_over
    return

label start:
    # SCENE 1: THE JOB BEGINS

    scene bg cubicle

    "The following morning."
    "You walk into the your office at 8.55 a.m., ready to begin your shift in a few minutes."
    "The office looks the same as it always was. You decide to slack off a little bit as you wait for your shift to begin"

    U "AHEMMMM!"
    Y "Gah! Wha-"
    U "Are you slacking off? When you should be WORKING?"
    Y "Uh- Who's speaking?"
    "You look around the room for the source of the voice."
    Y "Show yourself!"
    U "Answer my question first!"
    Y "I... well, my shift starts in a few minutes-"
    U "THESE NEW WORKERS! GOD!!"
    "You hear the voice sigh heavily, and you trace it back to the computer screen."

    scene bg computer
    with fade

    U "Do you think it is in any way professional to show up this late to work? Do you know how long I've been waiting? Do you?"
    Y "Sir, my shift hasn't even started-"
    U "A whole 3 minutes, that's how long! Three whole minutes!"
    U "Do you know I can fire you for that?"
    Y "Sir, who are you?"
    U "Who am I? Tsk."
    U "I'll tell you who I am. I am your supervisor."
    S "As you already know, your position has been demoted to Prompt Analyst. And I have been placed in charge of monitoring people like you so you don't screw us over."
    S "I can see you through your webcam, and I will pop in randomly to check your progress."
    Y "That's quite the invasion of my privacy, don't you th-"
    S "I really do not want to waste my time talking to you. Please, get your butt on the chair and listen up."

label tutorial:
    scene bg bedroom
    with fade

    show luke idle
    S "This is the Analyst Workspace, where you'll be spending most of your lousy existence."
    S "As you can see, we are viewing our client's webcam. There are also-"
    Y "Hold on. Are we spying on our users now?"
    S "We are NOT!"
    S "We are simply collecting useful data as we describe in our terms and conditions."
    Y "But-"
    S "Can it. I'm the one talking."
    S "See this button over here? That's your {b}memories{/b} tab."
    S "Whenever you need to respond to a prompt that needs context, you should first check the memories stored so that you pick the most appropriate response."
    S "Look, he's saying something."
    L "Hey Castor."
    L "Today's the anniversary."
    L "Could you make a shopping list based on the ingredients for the pie?"

    menu pie:
        "I'm sorry... what pie?":
            if pie_attempts == 1:
                L "Are you kidding me?"
                L "The pie we make for Martin's anniversary, dammit! Blueberry pie."
                $ pie_attempts += 1
                call patience(-1)
                jump pie
            elif pie_attempts > 1:
                L "Forget it. I'll do it myself."
                S "Ho-ho! You already pissed him off! And I already get to fire you!"
                S "Good riddance, bozo! Can't even read simple instructions."
                return
            else:
                L "..."
                L "The one we make during the anniversary."
                S "What the HELL are you doing??"
                S "Check the {b}memories{/b} folder before you respond, dummy!"
                $ pie_attempts += 1
                call patience(-1)
                jump pie
        "Here's a recipe for apple pie, usually made during anniversaries:":
            if pie_attempts > 1:
                    L "Forget it. I'll do it myself."
                    S "Ho-ho! You already pissed him off! And I already get to fire you!"
                    S "Good riddance, bozo! Can't even read simple instructions."
                    return
            L "Ugh."
            L "I mean the one we make for Martin's anniversary, goddamn it. Martin's favourite pie."
            S "Wonderful. You made him mad."
            S "Please do that again. I'd be honoured to fire you."
            $ pie_attempts += 1
            call patience(-1)
            jump pie
return

label game_over:
    screen game_over:
        text "You made Luke lose his patience." 
    return