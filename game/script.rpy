init -1 python:
    import random
    import math
    
    class PlayerStats:
        def __init__(self):
            self.technical = 20
            self.physical = 25
            self.mental = 15
            self.star_power = 5
            self.confidence = 30
            self.fitness = 80
            self.relationship = 30  # Relationship with manager
            
        def week_update(self):
            if self.fitness < 50:
                self.physical -= 2
                self.confidence -= 5
            self.fitness = max(0, min(100, self.fitness - 10))
            
    class GameState:
        def __init__(self):
            self.week = 1
            self.month = 1
            self.deadline_weeks = 12
            self.money = 50000
            self.fan_support = 10
            self.team_morale = 50
            self.victories = 0
            self.draws = 0
            self.losses = 0
            self.game_over = False
            self.ending = None
            
    gaga = PlayerStats()
    game = GameState()

init:
    define d = Character("Darrell", color="#c8ffc8", what_color="#ffffff")
    define v = Character("Vincent Ganiza", color="#ff4444", what_color="#ffcccc")
    define g = Character("Gaga", color="#ffff99", what_color="#ffffaa")
    define n = Character("Narrator", color="#aaaaaa")
    define unknown = Character("???", color="#ff99ff")
    
    define reporter = Character("Sports Reporter", color="#99ccff")
    define fan = Character("Fan", color="#99ff99")
    define teammate = Character("Teammate", color="#ffcc99")
    
    image bg office = "bg office.jpg"
    image bg training = "bg training.jpg"
    image bg locker = "bg locker room.jpg"
    image bg pitch = "bg soccer field.jpg"
    image bg vincent_office = "bg luxury office.jpg"
    image bg press = "bg press conference.jpg"
    image bg black = Solid("#000000")
    
    image darrell neutral = "darrell neutral.png"
    image darrell angry = "darrell angry.png"
    image darrell happy = "darrell happy.png"
    image gaga sad = "gaga sad.png"
    image gaga neutral = "gaga neutral.png"
    image gaga happy = "gaga happy.png"
    image gaga superstar = "gaga superstar.png"
    image vincent neutral = "vincent neutral.png"
    image vincent angry = "vincent angry.png"
    
    define audio.main_theme = "music/main_theme.ogg"
    define audio.training = "music/training.ogg"
    define audio.dramatic = "music/dramatic.ogg"
    define audio.victory = "music/victory.ogg"
    define audio.vincent_theme = "music/vincent_theme.ogg"

screen training_screen():
    modal True
    frame:
        style_group "stats"
        xalign 0.5 yalign 0.5
        xsize 800 ysize 600
        background "#333333"
        
        vbox:
            spacing 10
            xfill True
            yfill True
            
            frame:
                background "#555555"
                xfill True
                ysize 80
                hbox:
                    xfill True
                    spacing 20
                    text "Week [game.week]" size 24 color "#ffffff"
                    text "Month [game.month]" size 24 color "#ffffff"
                    text "Deadline: [game.deadline_weeks] weeks" size 24 color "#ff4444"
            
            frame:
                background "#444444"
                xfill True
                ysize 150
                vbox:
                    spacing 5
                    text "GAGA'S STATS" size 20 color "#ffff99"
                    hbox:
                        spacing 20
                        vbox:
                            text "Technical: [gaga.technical]" color "#99ff99"
                            text "Physical: [gaga.physical]" color "#99ff99"
                        vbox:
                            text "Mental: [gaga.mental]" color "#99ff99"
                            text "Star Power: [gaga.star_power]" color "#ffff99"
                        vbox:
                            text "Confidence: [gaga.confidence]%" color "#ff99ff"
                            text "Fitness: [gaga.fitness]%" color "#99ccff"
            
            frame:
                background "#555555"
                xfill True
                ysize 300
                vbox:
                    spacing 10
                    text "SELECT THREE TRAINING ACTIVITIES" size 18 color "#ffffff"
                    
                    hbox:
                        spacing 20
                        xalign 0.5
                        vbox:
                            textbutton "⚽ Technical Drills" action Return("tech") xminimum 200
                            text "+2-4 Technical" color "#99ff99" size 12
                            text "-5 Fitness" color "#ff9999" size 12
                        
                        vbox:
                            textbutton "💪 Physical Training" action Return("phys") xminimum 200
                            text "+2-4 Physical" color "#99ff99" size 12
                            text "-10 Fitness" color "#ff9999" size 12
                        
                        vbox:
                            textbutton "🧠 Mental Focus" action Return("mental") xminimum 200
                            text "+2-4 Mental" color "#99ff99" size 12
                            text "-3 Fitness" color "#ff9999" size 12
                    
                    hbox:
                        spacing 20
                        xalign 0.5
                        vbox:
                            textbutton "🌟 Media Training" action Return("star") xminimum 200
                            text "+3-5 Star Power" color "#ffff99" size 12
                            text "-2 Fitness" color "#ff9999" size 12
                        
                        vbox:
                            textbutton "❤️ Team Bonding" action Return("bond") xminimum 200
                            text "+2-5 Relationship" color "#99ccff" size 12
                            text "No fitness loss" color "#99ff99" size 12
                        
                        vbox:
                            textbutton "😴 Rest" action Return("rest") xminimum 200
                            text "+15 Fitness" color "#99ff99" size 12
                            text "No stat gains" color "#aaaaaa" size 12
            
            frame:
                background "#555555"
                xfill True
                ysize 50
                hbox:
                    xfill True
                    text "💰 Budget: $[game.money]" color "#99ff99"
                    text "❤️ Fan Support: [game.fan_support]%" color "#ff99ff"
                    text "📊 Record: [game.victories]W [game.draws]D [game.losses]L" color "#99ccff"

screen match_screen():
    modal True
    frame:
        style_group "stats"
        xalign 0.5 yalign 0.5
        xsize 800 ysize 500
        background "#333333"
        
        vbox:
            spacing 20
            xfill True
            
            text "MATCH DAY - WEEK [game.week]" size 30 color "#ffffff" xalign 0.5
            
            frame:
                background "#444444"
                xfill True
                ysize 200
                vbox:
                    spacing 10
                    text "TRAXXION FC vs OPPONENT" size 24 color "#ffff99" xalign 0.5
                    
                    hbox:
                        xalign 0.5
                        spacing 50
                        vbox:
                            text "TEAM STATS" size 18
                            text "Team Morale: [game.team_morale]%" 
                            text "Gaga Confidence: [gaga.confidence]%"
                        vbox:
                            text "OPPONENT" size 18
                            text "Strength: [opponent_strength]"
                            text "Aggression: [opponent_aggression]"
            
            frame:
                background "#555555"
                xfill True
                ysize 150
                vbox:
                    text "MATCH STRATEGY" size 20
                    hbox:
                        spacing 30
                        xalign 0.5
                        textbutton "⚡ ATTACKING" action Return("attack")
                        textbutton "⚖️ BALANCED" action Return("balanced")
                        textbutton "🛡️ DEFENSIVE" action Return("defensive")
            
            text "Choose your strategy carefully..." color "#aaaaaa" xalign 0.5

screen vincent_review_screen():
    modal True
    frame:
        style_group "stats"
        xalign 0.5 yalign 0.5
        xsize 700 ysize 500
        background "#330000"
        
        vbox:
            spacing 20
            xfill True
            
            text "VINCENT GANIZA'S REVIEW" size 30 color "#ff4444" xalign 0.5
            
            frame:
                background "#440000"
                xfill True
                ysize 200
                vbox:
                    spacing 10
                    text "PROGRESS REPORT - MONTH [game.month]"
                    hbox:
                        spacing 30
                        vbox:
                            text "Technical: [gaga.technical]" 
                            text "Physical: [gaga.physical]"
                            text "Mental: [gaga.mental]"
                        vbox:
                            text "Star Power: [gaga.star_power]"
                            text "Confidence: [gaga.confidence]"
                            text "Fan Support: [game.fan_support]%"
            
            frame:
                background "#550000"
                xfill True
                ysize 150
                vbox:
                    text "REQUIREMENTS:" size 18
                    text "• At least two stats above 30" 
                    text "• Fan Support above 20%"
                    text "• No recent public embarrassments"
                    
            textbutton "Face Vincent" action Return() xalign 0.5

label start:
    play music main_theme fadein 1.0
    
    scene bg black
    with fade
    
    n "Traxxion Football Club."
    n "A team with history. A team with potential."
    n "But most importantly... a team with a problem."
    
    scene bg office
    show darrell neutral at left
    with dissolve
    
    d "..."
    d "So this is it. My first day as manager."
    
    unknown "Manager Darrell?"
    
    show vincent neutral at right
    with dissolve
    
    v "Welcome to Traxxion. I'm Vincent Ganiza."
    v "I'm the one who signs the checks around here."
    
    d "Mr. Ganiza, it's an honor—"
    
    v "Save it. I don't care about honor. I care about results."
    
    show vincent angry
    
    v "Your predecessor thought he could take it easy. Develop players slowly. Build for the 'future.'"
    v "He's now managing a semi-pro team in a country you've never heard of."
    
    d "I understand. I won't let you down."
    
    v "Let me show you why you're really here."
    
    scene bg training
    show vincent neutral at right
    show darrell neutral at left
    with dissolve
    
    v "See that kid? The one tripping over the ball?"
    
    show gaga sad at center
    with dissolve
    
    g "*falls* Oof! Sorry! I'm okay!"
    
    teammate "*sighs* Every single time..."
    
    d "He's... uh..."
    
    v "Pathetic. Hopeless. A complete failure at soccer."
    
    show vincent angry
    
    v "And you're going to turn him into a superstar."
    
    d "Wait... what? Him?"
    
    v "His name is Gaga. He's 19. He's been rejected by every academy in the country."
    v "He has two left feet, no stamina, and cries when he misses a shot."
    
    d "Then why—"
    
    v "Because I see something others don't. Raw charisma. An underdog story. The public LOVES a failure who succeeds."
    
    show vincent neutral
    
    v "You have THREE MONTHS, Darrell."
    v "Make Gaga into a player worth watching. Build his star power. Get the fans to love him."
    v "Fail, and you're fired. Simple as that."
    
    menu:
        v "Do you accept this challenge?"
        
        "Absolutely. I'll make him a star.":
            d "I won't let you down, Mr. Ganiza."
            v "We'll see. Don't make me regret this."
            
        "This is insane. He can't play football.":
            d "Mr. Ganiza, with respect, this kid can barely stand."
            show vincent angry
            v "Did I ask for your opinion? I asked if you accept."
            v "Last chance, Darrell. Yes or no?"
            d "...Yes. I'll do it."
            v "Good answer. For your sake."
    
    show vincent neutral
    v "You start Monday. Your first review is in one month."
    v "Don't disappoint me, Darrell. People who disappoint me... disappear."
    
    hide vincent with dissolve
    
    show gaga sad at right
    show darrell neutral at left
    
    g "Um... are you the new manager?"
    g "Sorry about before. I'm really clumsy. Everyone says so."
    
    d "Gaga, right? I'm Darrell. I'll be working with you."
    
    g "Working with me? But... but I'm terrible. I'm the worst player here."
    g "The last manager said I should consider a different sport. Or maybe just... different hobbies entirely."
    
    d "Well, I'm not your last manager. And I see potential."
    
    g "Really? You're not just messing with me?"
    
    menu:
        d "I'm serious. We're going to work hard together."
        
        "Be encouraging":
            d "Gaga, everyone starts somewhere. I believe in you."
            $ gaga.confidence += 10
            $ gaga.relationship += 5
            g "Wow... nobody's ever said that before. Thanks, boss!"
            
        "Be firm but honest":
            d "Look, you ARE terrible right now. But that can change if you work."
            $ gaga.confidence += 5
            $ gaga.mental += 2
            g "Yeah... yeah, you're right. I need to work harder."
            
        "Be skeptical":
            d "...Let's just see what happens."
            $ gaga.confidence -= 5
            g "Oh... okay. I'll try my best."
    
    d "Now let's get started. We have a lot of work to do."
    
    scene bg black
    with fade
    
    n "And so begins your journey with Gaga."
    n "Three months. Twelve weeks. One impossible dream."
    n "Welcome to Traxxion, Manager Darrell."
    n "Vincent Ganiza is watching."
    
    jump week_loop

label week_loop:
    if game.game_over:
        jump game_over
        
    if game.deadline_weeks <= 0:
        jump vincent_review
        
    scene bg office
    show darrell neutral at left
    
    n "Week [game.week] - [4-game.month] months until Vincent's review"
    
    $ random_event = random.randint(1, 20)
    if random_event <= 3:
        jump random_event_handler
    
    $ training_count = 0
    $ training_results = []
    
label training_loop:
    if training_count >= 3:
        jump after_training
        
    call screen training_screen
    
    $ activity = _return
    $ training_count += 1
    
    if activity == "tech":
        $ gain = random.randint(2, 4)
        $ gaga.technical += gain
        $ gaga.fitness -= 5
        $ training_results.append("Technical +[gain]")
        
    elif activity == "phys":
        $ gain = random.randint(2, 4)
        $ gaga.physical += gain
        $ gaga.fitness -= 10
        $ training_results.append("Physical +[gain]")
        
    elif activity == "mental":
        $ gain = random.randint(2, 4)
        $ gaga.mental += gain
        $ gaga.fitness -= 3
        $ training_results.append("Mental +[gain]")
        
    elif activity == "star":
        $ gain = random.randint(3, 5)
        $ gaga.star_power += gain
        $ gaga.fitness -= 2
        $ game.fan_support += random.randint(1, 3)
        $ training_results.append("Star Power +[gain]")
        
    elif activity == "bond":
        $ gain = random.randint(2, 5)
        $ gaga.relationship += gain
        $ game.team_morale += random.randint(1, 3)
        $ training_results.append("Relationship +[gain]")
        
    elif activity == "rest":
        $ gaga.fitness += 15
        $ gaga.fitness = min(100, gaga.fitness)
        $ training_results.append("Fitness +15")
        
    $ gaga.technical = min(100, gaga.technical)
    $ gaga.physical = min(100, gaga.physical)
    $ gaga.mental = min(100, gaga.mental)
    $ gaga.star_power = min(100, gaga.star_power)
    $ gaga.confidence = min(100, gaga.confidence)
    
    jump training_loop

label after_training:
    scene bg training
    show darrell happy at left
    show gaga neutral at right
    
    d "Good work this week, Gaga. Let's see how you did."
    
    $ result_text = ", ".join(training_results)
    n "Training results: [result_text]"
    
    jump match_day

label match_day:
    $ opponent_strength = random.randint(30, 70)
    $ opponent_aggression = random.randint(1, 10)
    
    scene bg locker
    show darrell neutral at left
    show gaga neutral at right
    
    d "Match day, Gaga. You ready?"
    
    g "I... I think so? My stomach feels weird."
    
    $ pre_match_confidence = gaga.confidence
    
    menu:
        d "How are you feeling?"
        
        "You've got this! Be confident!":
            $ gaga.confidence += 10
            g "Yeah! I can do this!"
            
        "Just do your best. That's all I ask.":
            $ gaga.confidence += 5
            g "Okay, boss. I'll try."
            
        "Try not to embarrass yourself out there.":
            $ gaga.confidence -= 15
            g "...Great. Thanks for the support."
    
    call screen match_screen
    
    $ strategy = _return
    
    $ gaga_performance = (
        (gaga.technical * 0.3) +
        (gaga.physical * 0.2) +
        (gaga.mental * 0.2) +
        (gaga.confidence * 0.2) +
        (game.team_morale * 0.1)
    )
    
    if strategy == "attack":
        $ gaga_performance *= 1.2
        $ gaga.fitness -= 15
    elif strategy == "defensive":
        $ gaga_performance *= 0.9
        $ gaga.fitness -= 5
    else:
        $ gaga_performance *= 1.0
        $ gaga.fitness -= 10
    
    $ team_performance = gaga_performance + random.randint(-10, 10)
    $ opponent_performance = opponent_strength + random.randint(-5, 5)
    
    scene bg pitch
    with fade
    
    if team_performance > opponent_performance + 10:
        $ game.victories += 1
        $ gaga.confidence += 15
        $ game.fan_support += 10
        $ game.team_morale += 5
        $ gaga.star_power += 3
        
        play music victory
        n "TRAXXION WINS! [team_performance] - [opponent_performance]"
        n "Gaga played amazingly! The fans are cheering!"
        
        if gaga_performance > 70:
            g "I DID IT! I ACTUALLY DID IT!"
            d "Incredible performance, Gaga!"
            
    elif team_performance > opponent_performance:
        $ game.victories += 1
        $ gaga.confidence += 8
        $ game.fan_support += 5
        $ game.team_morale += 2
        $ gaga.star_power += 1
        
        play music victory
        n "TRAXXION WINS! [team_performance] - [opponent_performance]"
        n "A solid performance from the team."
        
        g "We won! We actually won!"
        
    elif team_performance > opponent_performance - 5:
        $ game.draws += 1
        $ gaga.confidence += 2
        $ game.fan_support += 1
        
        n "IT'S A DRAW! [team_performance] - [opponent_performance]"
        n "Not a loss, but not a win either."
        
        g "We didn't lose. That's... something, right?"
        
    else:
        $ game.losses += 1
        $ gaga.confidence -= 10
        $ game.fan_support -= 5
        $ game.team_morale -= 3
        
        if gaga.confidence < 20:
            play music dramatic
            
        n "TRAXXION LOSES! [opponent_performance] - [team_performance]"
        
        if gaga_performance < 30:
            g "*crying* I'm sorry... I'm so sorry... I ruined everything..."
            d "It's okay, Gaga. We'll work harder."
        else:
            g "We'll get them next time. I know it."
    
    scene bg locker
    show darrell neutral at left
    show gaga neutral at right
    
    d "Rest up. Next week we train again."
    
    $ game.week += 1
    $ game.deadline_weeks -= 1
    
    if game.week % 4 == 0:
        $ game.month += 1
        jump vincent_review
    
    jump week_loop

label vincent_review:
    scene bg vincent_office
    play music vincent_theme
    
    show vincent neutral at right
    show darrell neutral at left
    with dissolve
    
    v "Darrell. One month done. Time for your review."
    
    call screen vincent_review_screen
    
    $ stats_requirement = (gaga.technical >= 30 and gaga.physical >= 30) or (gaga.star_power >= 30 and gaga.mental >= 30)
    $ fan_requirement = game.fan_support >= 20
    
    if stats_requirement and fan_requirement:
        show vincent neutral
        v "Not bad, Darrell. Not bad at all."
        v "Gaga is showing improvement. The fans are talking about him."
        
        if gaga.star_power >= 40:
            v "And that star power is growing. I'm seeing merchandise sales."
            v "Keep this up, and we'll talk about a bonus."
            $ game.money += 20000
        else:
            v "But I want more star power. Make him marketable. Understood?"
            
        $ game.deadline_weeks += 4
        $ game.fan_support += 5
        
    else:
        show vincent angry
        v "This is UNACCEPTABLE, Darrell."
        v "Gaga is still a nobody. The fans don't care. His stats are pathetic."
        
        menu:
            v "What do you have to say for yourself?"
            
            "Give me another chance. I'll fix this.":
                d "Please, Mr. Ganiza. One more month. I know what I did wrong."
                v "...Fine. One more month. But this is your LAST chance."
                $ game.deadline_weeks += 4
                
            "I need more resources. Better facilities.":
                d "If I had better training equipment, I could—"
                v "Excuses. I don't pay for EXCUSES."
                v "You have one month. No more budget. Succeed or leave."
                $ game.deadline_weeks += 4
                
            "Maybe this was a mistake. I should resign.":
                d "You're right. I can't do this."
                v "Finally, some honesty from you."
                v "Security will escort you out. Goodbye, Darrell."
                $ game.game_over = True
                $ game.ending = "fired"
                jump game_over
    
    if game.month >= 3:
        jump final_review
    else:
        jump week_loop

label final_review:
    scene bg vincent_office
    show vincent neutral at right
    show darrell neutral at left
    
    v "Three months. The experiment is complete."
    v "Let's see what you've done with my investment."
    
    $ total_stats = gaga.technical + gaga.physical + gaga.mental + gaga.star_power
    $ average_stat = total_stats / 4
    
    if average_stat >= 70 and gaga.star_power >= 80:
        scene bg press
        show gaga superstar at center
        show darrell happy at left
        show vincent neutral at right
        
        reporter "Gaga! Gaga! Over here!"
        reporter "You've been called the 'Miracle of Traxxion'! How do you feel?"
        
        g "I feel... amazing! None of this would be possible without Manager Darrell!"
        
        v "*(to Darrell)* I have to admit. I doubted you at first."
        v "But you delivered beyond my expectations."
        v "Gaga is now worth millions. Traxxion is on the map."
        v "You've earned your place here, Darrell. For as long as you want it."
        
        d "Thank you, Mr. Ganiza."
        
        v "Call me Vincent. We're partners now."
        
        n "GAGA SUPERSTAR ENDING - ACHIEVED"
        n "You transformed a failure into a legend."
        n "Vincent Ganiza's faith was rewarded."
        n "Traxxion FC rises to glory."
        
        $ game.ending = "superstar"
        jump credits
        
    elif average_stat >= 50 and gaga.star_power >= 60:
        scene bg training
        show gaga neutral at center
        show darrell happy at left
        show vincent neutral at right
        
        v "Solid work, Darrell. Gaga is a respectable player now."
        v "Not a superstar, but a solid professional."
        
        g "I'm just happy to play football. Thank you for believing in me."
        
        d "You earned it, Gaga. You worked hard."
        
        v "I'm satisfied. You keep your job. Traxxion keeps growing."
        v "Not the fairy tale I wanted, but acceptable."
        
        n "SOLID PROFESSIONAL ENDING"
        n "Gaga finds his place in the football world."
        n "Not a superstar, but a respected player."
        n "Darrell keeps his job at Traxxion."
        
        $ game.ending = "solid"
        jump credits
        
    elif average_stat >= 30:
        scene bg office
        show darrell neutral at left
        show vincent neutral at right
        
        v "Well. It's been three months."
        v "Gaga improved. Slightly."
        v "But he's not a star. He's not even particularly good."
        
        g "*(off-screen)* I tried my best..."
        
        v "Your best wasn't good enough, Darrell."
        v "I'm not firing you. But I'm reducing your responsibilities."
        v "Gaga will be released at the end of the season."
        v "Maybe next time, don't waste my money on lost causes."
        
        n "AVERAGE JOURNEY ENDING"
        n "Gaga fades into obscurity."
        n "Darrell keeps working, but the magic is gone."
        n "Vincent Ganiza moves on to his next project."
        
        $ game.ending = "average"
        jump credits
        
    else:
        scene bg vincent_office
        show vincent angry at center
        show darrell sad at left
        
        v "Three months. MILLIONS of my money."
        v "And Gaga is STILL a laughing stock."
        
        d "I tried everything. He just—"
        
        v "I don't want excuses. I want RESULTS."
        v "You promised me a superstar. You delivered a clown."
        
        show vincent neutral
        v "Security will escort you out. Your office will be cleared by noon."
        
        d "Please, just one more chance—"
        
        v "One more chance? I gave you THREE MONTHS of chances."
        v "You failed, Darrell. That's all there is to it."
        
        hide darrell with dissolve
        
        v "*(to himself)* Now I need to find someone who can actually do the job."
        v "Maybe I should handle this myself..."
        
        n "FAILURE ENDING"
        n "Darrell is fired from Traxxion FC."
        n "Gaga returns to obscurity."
        n "Vincent Ganiza begins searching for a new manager."
        n "The experiment is over."
        
        $ game.ending = "fired"
        jump credits

label random_event_handler:
    scene bg training
    
    if random_event == 1:
        show reporter at right
        show darrell neutral at left
        
        reporter "Manager Darrell! A word about Gaga?"
        reporter "There are rumors he's actually improving. Any comment?"
        
        menu:
            "How do you respond?"
            
            "Gaga is going to be a superstar.":
                $ gaga.confidence += 5
                $ game.fan_support += 3
                reporter "Bold claim! We'll be watching!"
                
            "He's working hard. That's all I'll say.":
                $ gaga.mental += 2
                reporter "Playing it safe. We'll see."
                
            "No comment.":
                $ game.fan_support -= 2
                reporter "Disappointing. The fans want to hear from you."
                
    elif random_event == 2:
        show gaga sad at center
        
        g "Boss! I twisted my ankle in training!"
        
        menu:
            "What should we do?"
            
            "Rest immediately. Don't push it.":
                $ gaga.fitness -= 10
                $ gaga.relationship += 5
                g "Thanks for caring, boss."
                
            "Walk it off. You're fine.":
                $ gaga.fitness -= 20
                $ gaga.relationship -= 5
                $ gaga.confidence -= 5
                g "*limping* O-okay..."
                
    elif random_event == 3:
        show fan at right
        
        fan "MR. DARRELL! I LOVE GAGA! Can you give him this?"
        
        menu:
            "Accept the gift?"
            
            "Of course. He'll appreciate it.":
                $ gaga.confidence += 5
                $ game.fan_support += 2
                fan "YAY! Tell him we believe in him!"
                
            "Sorry, no gifts. It's against team policy.":
                $ game.fan_support -= 3
                fan "Oh... that's disappointing."
    
    jump week_loop

label game_over:
    scene bg black
    with fade
    
    if game.ending == "fired":
        n "VINCENT GANIZA ENTERS THE LOCKER ROOM."
        n "YOUR OFFICE KEY IS ON THE TABLE."
        n "YOU'RE DONE AT TRAXXION."
        
        show vincent angry at center
        v "I gave you everything. Resources. Time. Trust."
        v "And you gave me NOTHING."
        v "Get out of my sight, Darrell. Before I do something we'll both regret."
        
    elif game.ending == "superstar":
        n "YOU DID THE IMPOSSIBLE."
        n "GAGA IS A SUPERSTAR."
        n "VINCENT GANIZA SMILES FOR THE FIRST TIME."
        
    elif game.ending == "solid":
        n "A SOLID JOB. NOTHING MORE, NOTHING LESS."
        n "YOU KEEP YOUR JOB. GAGA KEEPS PLAYING."
        n "VINCENT IS... SATISFIED."
        
    elif game.ending == "average":
        n "AN AVERAGE RESULT FOR AN AVERAGE MANAGER."
        n "GAGA FADES AWAY. YOU FADE WITH HIM."
        n "VINCENT MOVES ON."
        
    else:
        n "GAME OVER"
        
    jump credits

label credits:
    scene bg black
    with fade
    
    n "GAGA SUPERSTAR: TRAXXION RISING"
    n " "
    n "MANAGER DARRELL EDITION"
    n " "
    n "Created with Ren'Py"
    n " "
    n "Thank you for playing!"
    n " "
    n "VINCENT GANIZA SAYS:"
    if game.ending == "superstar":
        n "\"You proved me wrong, Darrell. I'm impressed.\""
    elif game.ending == "solid":
        n "\"Acceptable. But I expect more next time.\""
    elif game.ending == "average":
        n "\"I've already forgotten your name.\""
    else:
        n "\"I told you so.\""
    
    n " "
    n "THE END"
    
    return

  