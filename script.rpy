# the patience meter
# not the best name, but this keeps track of Luke's relationship with AI
# updates after each phase in the story, and determines how Luke acts for the subsequent phase

default patience_meter = 0

# exploitation meter
# judges how well you've used Luke as a means of profiting the company
# determines if you get either the savior complex ending (<5) or our greatest asset (>=5)

default exploit_meter = 0

# memories stored by CastorGPT
# just as real AI models store info about the user to provide personalized responses, you have access to memories as well
define memories = {
    'pie': {
        'title':'Anniversary pie',
        'content':'Every year, User makes a homemade blueberry pie for Martin’s birthday. Blueberry pie was Martin’s favorite birthday treat, preferring it even over any cake.'
    },
    'mall':{
        'title':'Rockfields Mall grocery store',
        'content':'User notes that the prices at Rockfields grocery store are somehow cheaper than those at the store near his home.'
    },
    'recipe': {
        'title':'Berry Bonanza',
        'content':'User is frustrated about not being able to make Berry Bonanza milkshake, and would like to master it one step at a time.'
    },
    'mom': {
        'title':'Mother eating habits',
        'content':'User has noticed that his mother has been eating only noodles for lunch and supper.'
    },
    'rami': {
        'title':'Childhood nickname',
        'content':'User has an alternative name, “Rami.” This was his childhood nickname a long time ago.'
    },
    'drakon': {
        'title':'Drakon',
        'content': 'User’s favourite streamer is called Drakon. User adores Drakon’s determination because it inspires him to wrestle with his current situation.'
    },
    'real': {
        'title':'I’m not real',
        'content': 'User has had episodes of firm belief that I am a real person. They usually stem from distress.' 
    }
}

# some dialog options can only be accessed after you check memories. this set keeps track of which memories you've opened
default opened = set()

# this set makes sure you can't just see every memory from the start
default available = set()

# a screen to display each memory in its own little box
screen memory_entry(key):
    tag memory
    frame:
        xalign 0.5
        yalign 0.5
        background "#17191f"
        padding (24, 24)
        vbox:
            xsize 800
            xalign 0.5
            yalign 0.5
            spacing 30

            # create a screen for every memory
            text memories[key]['title']
            text memories[key]['content']
            use back_button()    

screen memory_button(key):
    textbutton memories[key]['title']:
        action Show('memory_entry', key=key), Function(opened.add, key)

screen back_button():
    textbutton 'Back':
        action Hide('memory_entry'),  Show("buttons") 

screen buttons():
    tag memory
    vbox:
        xalign 0.5
        yalign 0.5
        for key in memories:
            use memory_button(key)

# label start:
#    call screen buttons
#    pause

    # show screen memory_folder
    # pause
    # hide screen memory_folder

## THE ACTUAL GAME

define L = Character("Luke")
define U = Character("???")
define S = Character("Supervisor")
define Y = Character("You")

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