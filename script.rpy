define config.console = True
 
define r = "{color=#E6CCC6}Rumi{/color}"

default relaxing_feeling = False
default nostalgic_feeling = False
default grief_feeling = False
default sad_feeling = False
default happy_feeling = False
default anxious_feeling = False
default something_feeling = False

image bg = im.Scale("images/ghibli1.0.jpg", 1980, 1080)
image r = "images/character.webp"
image bg2 = im.Scale("images/ghibli2.avif", 1980, 1080)
image bg3 = im.Scale("images/ghibli3.avif", 1980, 1080)
image bg4 = im.Scale("images/ghibli4.avif", 1980, 1080)
image bg5 = im.Scale("images/DIARY4.jpg", 1980, 1080)
transform r_position:
    xalign 0.9
    yalign 1.0
    zoom 2.0
transform float_away:
    xalign 0.5 yalign 0.65
    alpha 1.0
    ease 4.5 xalign 0.92 yalign 0.45 alpha 0.0

label start:
    play music "audio/cozy.mp3" fadein 0.5
    scene bg with dissolve
    window hide
    show r at r_position with dissolve
    centered  "{color=#E6CCC6}{b}WELCOME HOME{/b}❁{/color}"
    window hide
    r "{color=#E6CCC6}You are home.{/color}"
    r "{color=#E6CCC6}How have these few years been for you?{/color}"
    r "{color=#E6CCC6}Well, to talk about me, i have been bored to death since the day you left.{/color}"
    r "{color=#E6CCC6}Alot have changed, but lets not talk about that right here.{/color}"
    r "{color=#E6CCC6}Come inside please, you were missed.{/color}"
    scene bg2 with dissolve 
    show r at r_position with dissolve
    r "{color=#E6CCC6}Yes! it is the same, just how you wanted it to be.{/color}"
    r "{color=#E6CCC6}Haven't changed a thing, as you called it your cozy space, where you wanted to stay forever.{/color}"
    r "{color=#E6CCC6}And, now! that you are home, i wish you could feel that comfortable and loved all over again.{/color}"
    r "{color=#E6CCC6}Oh yes! and come i will show you, what all i have prepared for you.{/color}"
    scene bg4 with dissolve
    show r at r_position with dissolve  
    r "{color=#E6CCC6}It feels like nostalgia, right?{/color}"
    r "{color=#E6CCC6}How life can happen to someone, nobody is aware of that. I really missed you for all these years, i have cried my days for your remembrance, it was somewhere after a year when i completely lost your image and my hopes too.{/color}"
    r "{color=#E6CCC6}I thank you for coming back and being brave enough to enter this house.{/color}"
    r "{color=#E6CCC6}Well, well! let us not cry, it is a happy day after all. Come let me show you where you belong.{/color}"
    scene bg3 with dissolve
    show r at r_position with dissolve
    r "{color=#E6CCC6}How does it feel to be back again?{/color}"
    jump feel_choices

label feel_choices:
    menu:
        "Relaxing" if not relaxing_feeling:
            $ relaxing_feeling = True
            jump second_episode

        "Nostalgic" if not nostalgic_feeling:
            $ nostalgic_feeling = True
            jump second_episode

        "Grief" if not grief_feeling:
            $ grief_feeling = True
            jump second_episode

        "Sadness" if not sad_feeling:
            $ sad_feeling = True
            jump second_episode

        "Happiness" if not happy_feeling:
            $ happy_feeling = True 
            jump second_episode

        "Anxious" if not anxious_feeling:
            $ anxious_feeling = True
            jump second_episode
        
        "Something different" if not something_feeling:
            $ something_feeling = True 
            jump second_episode

label second_episode: 

    
    if relaxing_feeling:
        r "{color=#E6CCC6}I totally can understand you feeling this way.{/color}"        
            
    elif nostalgic_feeling:
        r "{color=#E6CCC6}I totally can understand you feeling this way.{/color}" 
    elif grief_feeling:
        r "{color=#E6CCC6}I totally can understand you feeling this way.{/color}"
    elif sad_feeling:
        r "{color=#E6CCC6}I totally can understand you feeling this way.{/color}"
    elif happy_feeling:
        r "{color=#E6CCC6}I totally can understand you feeling this way.{/color}"
    elif anxious_feeling:
        r "{color=#E6CCC6}I totally can understand you feeling this way.{/color}"
    else:
        
        $ player_feeling = renpy.input("can you describe what is it?", length=30)
        $ player_feeling = player_feeling.strip()

        if player_feeling != "":
            
            r "{color=#E6CCC6}I totally can understand you feeling this way.{/color}"
            r "{color=#E6CCC6}It is not easy to face solitude and your own self.{/color}"
    jump third_episode

label third_episode:
    show r at r_position with dissolve
    r "{color=#E6CCC6}Oh! i will leave you now, you must want to have your alone time....{/color}"
    r "{color=#E6CCC6}I will leave you at it.{/color}"
    r "{color=#E6CCC6}Do whatever feels like the best for you.{/color}"
    r "{color=#E6CCC6}And, also i just wanted to say....{/color}"
    r "{color=#E6CCC6}{b}YOU ARE LOVED{/b}.{/color}"
    hide r with dissolve
    jump fourth_episode

label fourth_episode:
    "I know it is hard for you to look at the world within you"
    "And, i exist because of your existence"
    "I just wanted to state this out.."
    "If you want to you can feel free to write anything and everything here"
    "I promise to keep your solitude forever and ever within me"
    "whenever you are ready, pour your thoughts on this glowing page. Nobody else will judge it."
    show bg5 with dissolve
    window hide
    $ diary_page = renpy.input("{b}Write what you feel{/b}", length = 500)
    $ diary_page = diary_page.strip()
    window show

    if diary_page != "":
        "It is between you and me, and it will forever remain so"
        "I hope to see you soon(❁´◡`❁)"
        "As Rumi said earlier, you are at...."
        "{b}YOUR HOME{/b}."
        "'[diary_page]'"

    
        show paper_boat at float_away
        "these thoughts deserve a space of their own and..."
        pause 3.5
        hide paper_boat
        show r at r_position with dissolve
        r "You did it."
        r "Light as feather"
        r "Live cause you deserve to."
        r "Live cause this world deserves you."
    else:
        "It did not felt right? it is okay"
        "I have waited for you forever, but now that you are here i am contended with your existence only"
        "These soft pages are always waiting for you"
        "ALWAYS HERE"
        "{b}IN YOUR HOME.{/b}"
    




    return
