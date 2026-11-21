"""VO script — full spoken lines for the dialogue beats, scripted not recorded.

What this is: for 40 dialogue beats, every choice in audio.vo_lines()
gets a full spoken line here — the line the actor actually says in the
recording session. The registry line (audio.vo_lines) is the choice the
player makes plus the response fragment the game already stores; this
script expands that fragment into a complete, speakable line in the
character's voice, with a direction note for the actor. Nothing here is
recorded: every entry has status "scripted — no recording yet", and the
validator (validate_vo_script) enforces that no entry claims a recording
exists.

Rules the script follows, and the validator checks:
    - One scripted line per registry line: the line_ids for a beat are
      exactly the line_ids audio.vo_lines() has for that beat, so the
      script can never drift from the dialogue tables.
    - The speaker is who speaks the line: the name before the colon in
      the registry response when there is one (Tyler, Marlow, the
      foreman), else the beat's speaker from accessibility.SPEAKERS
      (or Josh, narrating, for the lines that are narration).
    - Lines are speakable: 5 to 70 words, plain sentences, no em
      dashes, no banned brands, no placeholder text. A line that is
      only a direction ("Say nothing") is written as narration.
    - Directions are short (one line of staging for the actor) and
      never contradict the beat: J19.2's lines are recorded, and the
      outcome is not decided, so no direction says what happens next.

Laptop steps (see Docs/vo-script.md): record per beat in script order,
one take per line plus a safety take; the file name for a take is the
line_id (P02.1.wav); import as SoundWave per the audio Blueprints.
"""

# Speakers who speak a scripted line. accessibility.SUBTITLE_STYLE
# covers the subtitle colours; this set covers the recording cast,
# including the one-line parts (Tyler, John, the foreman, the clerk,
# the driver, the aide, the donor) whose subtitle speaker defaults to
# the viewpoint character.
VO_SPEAKERS = {
    "Rivers", "Isabella", "Josh", "Ava", "Dylan", "Charlie", "Witmore",
    "Marlow", "Eddie", "Okafor", "Celia", "Priya", "Owen", "Assistant",
    "Officer", "Squad Leader", "Squad Medic", "FAR Leader", "FAR Commander",
    "FAR Recruiter", "Councilman", "Unit 14", "Tip Caller", "Investor",
    "Survivor", "Tyler", "John", "Foreman", "Clerk", "Driver", "Aide",
    "Donor", "narrator",
}

SCRIPTED = "scripted — no recording yet"

# beat_id -> [{line_id, speaker, text, direction, status}]
VO_SCRIPT = {
    # -- Intro: the gala, the night, the board, the lab ----------------
    "P02": [
        {"line_id": "P02.1", "speaker": "Rivers",
         "text": "Ladies and gentlemen, tonight the Echo is not a car. It is one point three five million lives, saved.",
         "direction": "Warm, certain, addressing the hall. The applause starts under the last words.",
         "status": SCRIPTED},
        {"line_id": "P02.2", "speaker": "Rivers",
         "text": "This is not about the car behind me. It is about a safer future for our children, and the road that gets us there.",
         "direction": "Slower, looking past the car to the back of the hall. Hopeful, not salesy.",
         "status": SCRIPTED},
    ],
    "P02a": [
        {"line_id": "P02a.1", "speaker": "Marlow",
         "text": "Tomorrow. The orders will not wait, and neither will the market. We announce the full release tomorrow.",
         "direction": "Clipped, impatient. He is already counting the orders.",
         "status": SCRIPTED},
        {"line_id": "P02a.2", "speaker": "Marlow",
         "text": "A review? The market will eat us alive. But noted. I will have the engineers look, and then we ship anyway.",
         "direction": "Scoffing, then a grudging concession. He does not mean the second half.",
         "status": SCRIPTED},
    ],
    "P04": [
        {"line_id": "P04.1", "speaker": "Assistant",
         "text": "Tomorrow, then. Full release. I will have the board papers ready before the doors open.",
         "direction": "Efficient, notebook already open. She has done this a hundred times.",
         "status": SCRIPTED},
        {"line_id": "P04.2", "speaker": "Assistant",
         "text": "A week? The orders will not wait. Tomorrow. I will tell the board you said so, and they will believe you.",
         "direction": "Surprised, then brisk. She is covering for him and they both know it.",
         "status": SCRIPTED},
    ],
    "P05": [
        {"line_id": "P05.1", "speaker": "Isabella",
         "text": "Flattery. I could tell you wrote it yourself. Say it again later, when the cameras are gone.",
         "direction": "Teasing, low, close to him. The gala noise falls away for a second.",
         "status": SCRIPTED},
        {"line_id": "P05.2", "speaker": "Isabella",
         "text": "Stay. Go show them the man I fell in love with. I will be right here when the lights come up.",
         "direction": "Warm and firm. She pushes him gently toward the stage.",
         "status": SCRIPTED},
    ],
    "I01a": [
        {"line_id": "I01a.1", "speaker": "Eddie",
         "text": "I will tell him myself. First thing. Nobody followed you on my watch and got away with it.",
         "direction": "Loyal, a little rattled. He means the promise more than he should.",
         "status": SCRIPTED},
        {"line_id": "I01a.2", "speaker": "Eddie",
         "text": "If you say so, ma'am. But I saw the headlights too, and I do not forget a car that follows us twice.",
         "direction": "Doubtful, trailing off. He drives on because she told him to.",
         "status": SCRIPTED},
    ],
    "R01a": [
        {"line_id": "R01a.1", "speaker": "Okafor",
         "text": "We will need a statement. Come in tomorrow. Bring everything you remember, even the parts that do not fit yet.",
         "direction": "Professional, patient. He has done this with grieving people before.",
         "status": SCRIPTED},
        {"line_id": "R01a.2", "speaker": "Okafor",
         "text": "The basics, then. Call me when you are ready. My number is on the card, and it does not go to voicemail.",
         "direction": "Gentle, letting him go. He watches Rivers leave before he writes anything down.",
         "status": SCRIPTED},
    ],
    "R02": [
        {"line_id": "R02.1", "speaker": "Rivers",
         "text": "She was, and always will be, my inspiration. Everything in this building started with her, and it ends with her.",
         "direction": "Eulogy. He is barely holding it together, and the room knows it.",
         "status": SCRIPTED},
        {"line_id": "R02.2", "speaker": "Rivers",
         "text": "She had such a bright future, and it was stripped away from me in an instant. I was not there. I should have been there.",
         "direction": "Breaking, quieter. The second sentence is almost to himself.",
         "status": SCRIPTED},
    ],
    "R02a": [
        {"line_id": "R02a.1", "speaker": "Celia",
         "text": "Then find them. But do not lose yourself doing it. She would not want that, and neither do I.",
         "direction": "Fierce and loving at once. An aunt who has already lost one person today.",
         "status": SCRIPTED},
        {"line_id": "R02a.2", "speaker": "Celia",
         "text": "She would want you to live. Remember that too. Grief is not the only thing she left you.",
         "direction": "Soft, a hand on his arm. She is the only person in the room who says it plainly.",
         "status": SCRIPTED},
    ],
    "S01a": [
        {"line_id": "S01a.1", "speaker": "Priya",
         "text": "Then we build it right. No shortcuts. If we are doing this, we do it like engineers, not like mourners.",
         "direction": "Steady, practical. She is the one keeping the lab from falling apart.",
         "status": SCRIPTED},
        {"line_id": "S01a.2", "speaker": "Owen",
         "text": "A propulsion test. Sure. And the portal in the next room is a coffee machine. I am in, either way.",
         "direction": "Dry, skeptical, loyal anyway. He does not believe the cover story for a second.",
         "status": SCRIPTED},
    ],
    "S02": [
        {"line_id": "S02.1", "speaker": "Assistant",
         "text": "Your wife would not want this. She would want you to stop, and to live with what happened, not to undo it.",
         "direction": "Quiet, brave. She knows he may fire her for saying it.",
         "status": SCRIPTED},
        {"line_id": "S02.2", "speaker": "Rivers",
         "text": "You have no idea what Isabella wants. You did not know her. Do not say her name like you did.",
         "direction": "Cold, cutting. The room goes silent after it.",
         "status": SCRIPTED},
    ],
    "T03": [
        {"line_id": "T03.1", "speaker": "Witmore",
         "text": "This might work. Tread carefully. The math is sound, but the math has never met a grieving man before.",
         "direction": "Scholarly, cautious, fascinated despite himself. He leans over the formula.",
         "status": SCRIPTED},
        {"line_id": "T03.2", "speaker": "Witmore",
         "text": "Go home and rest? No. Show me. If you came all this way, show me the whole of it, and do not leave anything out.",
         "direction": "Impatient with the small talk, hungry for the idea. He waves Rivers to the board.",
         "status": SCRIPTED},
    ],
}

VO_SCRIPT.update({
    # -- Trial 1 -------------------------------------------------------
    "B03a": [
        {"line_id": "B03a.1", "speaker": "Josh",
         "text": "Evening, officer. The officer nods back. He does not stop you, and you keep walking like you belong here.",
         "direction": "Narration, calm on the surface. The player is holding his breath.",
         "status": SCRIPTED},
        {"line_id": "B03a.2", "speaker": "Josh",
         "text": "You look away. His eyes stay on you a beat too long, and you count the steps to the corner in your head.",
         "direction": "Narration, tense. The suspicion is rising and he knows it.",
         "status": SCRIPTED},
    ],
    # -- Josh arc ------------------------------------------------------
    "J08.5": [
        {"line_id": "J08.5.1", "speaker": "Squad Leader",
         "text": "Good. Stay cold. That is the whole job, and the only way anyone here gets home tonight.",
         "direction": "Flat, approving. He has already moved on to the next order.",
         "status": SCRIPTED},
        {"line_id": "J08.5.2", "speaker": "Squad Leader",
         "text": "It is war. Remember that. Whatever you saw, it was war, and war does not apologize to anyone.",
         "direction": "A long look, then the line, like a door closing. He means it as a warning.",
         "status": SCRIPTED},
    ],
    "J09.1": [
        {"line_id": "J09.1.1", "speaker": "Dylan",
         "text": "How do you know that? Nobody knows that. Nobody. So how do you know my birthday is that day?",
         "direction": "Stunned, then suspicious. He steps back half a step.",
         "status": SCRIPTED},
        {"line_id": "J09.1.2", "speaker": "Ava",
         "text": "I never told anyone about that. I never told anyone. Violet and mint, and you just said it like you were there.",
         "direction": "Shaken, quiet. She is looking at him like he is a ghost.",
         "status": SCRIPTED},
        {"line_id": "J09.1.3", "speaker": "Charlie",
         "text": "Okay. That is actually funny. Who are you? No, really, who are you, because nobody talks like that.",
         "direction": "A laugh that does not quite land. He is covering how strange this is.",
         "status": SCRIPTED},
    ],
    "J09.3": [
        {"line_id": "J09.3.1", "speaker": "Ava",
         "text": "A boy. A bodega. I do not know why I know that. I keep seeing it, and I do not know whose memory it is.",
         "direction": "Half remembering, frightened by her own words. She is not acting.",
         "status": SCRIPTED},
        {"line_id": "J09.3.2", "speaker": "Josh",
         "text": "Ava looks at you for a long time. Then she passes out, and you catch her before she hits the floor.",
         "direction": "Narration, gentle. Let it go was the choice, and it costs him.",
         "status": SCRIPTED},
    ],
    "J10.8": [
        {"line_id": "J10.8.1", "speaker": "Rivers",
         "text": "Then we are still in this. Good. Drive. Do not stop for anything until the gates are behind us.",
         "direction": "Wounded but commanding. He is running on willpower alone.",
         "status": SCRIPTED},
        {"line_id": "J10.8.2", "speaker": "Rivers",
         "text": "Wake me at the gates. His eyes are already closing, and the convoy keeps moving without him.",
         "direction": "Narration, then his line, barely awake. The medic keeps working.",
         "status": SCRIPTED},
    ],
    "J11.3": [
        {"line_id": "J11.3.1", "speaker": "Dylan",
         "text": "Two hundred people against a fortress? We need the F.A.R. Without them this is not a march, it is a funeral.",
         "direction": "Blunt, practical. He is the one doing the counting.",
         "status": SCRIPTED},
        {"line_id": "J11.3.2", "speaker": "Charlie",
         "text": "The F.A.R. it is. They have the numbers, and they have been waiting for someone to ask them.",
         "direction": "Decisive, relieved. Somebody finally said the obvious thing.",
         "status": SCRIPTED},
    ],
    "J12.3": [
        {"line_id": "J12.3.1", "speaker": "FAR Leader",
         "text": "The war took them. Dylan does not talk about it. Now you know why he fights, and why he never stops.",
         "direction": "Quiet, respectful. She is trusting Josh with something Dylan never told him.",
         "status": SCRIPTED},
        {"line_id": "J12.3.2", "speaker": "FAR Leader",
         "text": "The plan is the protest. The protest is the plan. Everything else is just waiting for the day.",
         "direction": "Firm, redirecting. The past is closed; the work is ahead.",
         "status": SCRIPTED},
    ],
    "J13.3": [
        {"line_id": "J13.3.1", "speaker": "FAR Leader",
         "text": "Prove it. One fact. Now. The knife lowers, a fraction, and he is listening even though he does not want to be.",
         "direction": "Threatening, but listening. The knife is the punctuation, not the point.",
         "status": SCRIPTED},
        {"line_id": "J13.3.2", "speaker": "FAR Leader",
         "text": "A protest? Against that? You are either brave or stupid. The knife lowers, a fraction, while he decides which.",
         "direction": "Incredulous, almost laughing. He has heard brave plans before.",
         "status": SCRIPTED},
        {"line_id": "J13.3.3", "speaker": "Dylan",
         "text": "He is with me. The knife lowers, and Dylan does not blink, because he has already decided for both of them.",
         "direction": "Calm, absolute. The vouch lands like a door opening.",
         "status": SCRIPTED},
    ],
    "J17.1": [
        {"line_id": "J17.1.1", "speaker": "Rivers",
         "text": "I remember the bodega. I remember all of it. The boy, the owner, the shot that never happened, and everything I did after.",
         "direction": "Breaking open. The memory is flooding back and he cannot stop it.",
         "status": SCRIPTED},
        {"line_id": "J17.1.2", "speaker": "Rivers",
         "text": "Isabella. I did this for her. Look what I did for her. Look at the world I built out of her death.",
         "direction": "Grief turning to horror at his own hands. He is seeing it for the first time.",
         "status": SCRIPTED},
    ],
    "J19.2": [
        {"line_id": "J19.2.1", "speaker": "Dylan",
         "text": "Do it, then. If that is what we came for. His voice is steady, and that is what makes it terrible.",
         "direction": "Recorded, outcome not decided. He is not cruel, he is certain.",
         "status": SCRIPTED},
        {"line_id": "J19.2.2", "speaker": "Charlie",
         "text": "We are not them. We never were. Killing a kid makes us the Death Squad, and I did not come here to become them.",
         "direction": "Recorded, outcome not decided. He says it like a line he has rehearsed for years.",
         "status": SCRIPTED},
        {"line_id": "J19.2.3", "speaker": "Ava",
         "text": "Talk to him. He is a nerd in a library, not a monster yet. That is what Ava would have said, and Josh hears her say it.",
         "direction": "Recorded, outcome not decided. Her voice, remembered, not present.",
         "status": SCRIPTED},
    ],
    "JE.2": [
        {"line_id": "JE.2.1", "speaker": "Josh",
         "text": "We are here to save one point three five million lives. The crowd rises, and for a second it is ten years ago.",
         "direction": "Word for word, as Rivers gave it. He is wearing another man's speech like a suit.",
         "status": SCRIPTED},
        {"line_id": "JE.2.2", "speaker": "Josh",
         "text": "We are here because someone remembered. The crowd rises, and this time the reason is his own.",
         "direction": "His own speech at last. Slower, surer, and entirely his.",
         "status": SCRIPTED},
    ],
    "JE.3": [
        {"line_id": "JE.3.1", "speaker": "Ava",
         "text": "I could tell. Ava smiles, and the credits roll, and the gala is only a memory now.",
         "direction": "Warm, knowing. The last line of the game, said like a secret.",
         "status": SCRIPTED},
        {"line_id": "JE.3.2", "speaker": "Josh",
         "text": "Say nothing. Just hold her hand. The credits roll, and nothing else needs saying.",
         "direction": "Narration, quiet. The choice was silence, and it was enough.",
         "status": SCRIPTED},
    ],
})

VO_SCRIPT.update({
    # -- Trials 2-7 ----------------------------------------------------
    "T2B.6": [
        {"line_id": "T2B.6.1", "speaker": "Tyler",
         "text": "The child, then. Go. I will hold the door, and you get the kid out before the smoke takes the stairs.",
         "direction": "Urgent, no hesitation. The choice is made before the sentence ends.",
         "status": SCRIPTED},
        {"line_id": "T2B.6.2", "speaker": "John",
         "text": "The can, then. Fast. Thirty people live in this building, and the fire does not care who is a child.",
         "direction": "Grim, practical. He is already moving toward the can as he speaks.",
         "status": SCRIPTED},
    ],
    "T3B.3": [
        {"line_id": "T3B.3.1", "speaker": "Donor",
         "text": "He blocked Rivers for a kickback. He will do it again next year, and the year after that, because nobody ever stops him.",
         "direction": "Bitter, confessional. He is bragging and confessing at the same time.",
         "status": SCRIPTED},
        {"line_id": "T3B.3.2", "speaker": "Donor",
         "text": "Years. Rivers lost years because of that man. Years he could have spent building, spent instead begging for permission.",
         "direction": "Quiet, angry on Rivers' behalf. The donor did not expect to feel this.",
         "status": SCRIPTED},
    ],
    "T3B.7": [
        {"line_id": "T3B.7.1", "speaker": "Assistant",
         "text": "Then why does it feel like it is about you now? You say her name, but you are the one standing in the spotlight.",
         "direction": "Sharp, timed. Ten seconds, and she uses every one of them.",
         "status": SCRIPTED},
        {"line_id": "T3B.7.2", "speaker": "Assistant",
         "text": "Fix it? Or own it? There is a difference, and you have never once said which one you want.",
         "direction": "Cold, precise. She is not asking a question, she is handing him a mirror.",
         "status": SCRIPTED},
    ],
    "T3B.12": [
        {"line_id": "T3B.12.1", "speaker": "Rivers",
         "text": "It was for Isabella. It was always for Isabella. You say it again, and it sounds thinner this time, even to you.",
         "direction": "Narration and line together. The justification is wearing out.",
         "status": SCRIPTED},
        {"line_id": "T3B.12.2", "speaker": "Rivers",
         "text": "It was for the city. The city needed it. You say it, and the city did not ask, and you know that too.",
         "direction": "Narration and line together. He is trying on a new reason, and it does not fit.",
         "status": SCRIPTED},
    ],
    "T4B.4": [
        {"line_id": "T4B.4.1", "speaker": "Unit 14",
         "text": "He takes it. He forgets your face. Money is quiet, and quiet is all he wants from this conversation.",
         "direction": "Narration, flat. The bribe works because nobody here wants a scene.",
         "status": SCRIPTED},
        {"line_id": "T4B.4.2", "speaker": "Unit 14",
         "text": "He goes pale. He will not talk. He will not sleep, either, and you will carry that with you.",
         "direction": "Narration, uneasy. The threat works, and it costs something.",
         "status": SCRIPTED},
        {"line_id": "T4B.4.3", "speaker": "Foreman",
         "text": "Then why are you here? You have no good answer, and the foreman knows it before you do.",
         "direction": "Narration, then his line, genuinely puzzled. The truth has no cover story.",
         "status": SCRIPTED},
    ],
    "T5B.4": [
        {"line_id": "T5B.4.1", "speaker": "Clerk",
         "text": "Oh. Sorry. The red box, then. She waves you through, embarrassed at having questioned you at all.",
         "direction": "Flustered, apologetic. The disguise worked a little too well.",
         "status": SCRIPTED},
        {"line_id": "T5B.4.2", "speaker": "Clerk",
         "text": "Of course. Sorry, sir. She nods and lets you pass, and the judge's name opens every door in this building.",
         "direction": "Deferential, quick. She is already looking at the next person in line.",
         "status": SCRIPTED},
    ],
    "T6B.4": [
        {"line_id": "T6B.4.1", "speaker": "Driver",
         "text": "Riverside? I have never heard of it. He turns around, and the van never leaves, and the family never hears the knock.",
         "direction": "Narration, then his line, confused. The wrong address is a whole life, rerouted.",
         "status": SCRIPTED},
        {"line_id": "T6B.4.2", "speaker": "Driver",
         "text": "A better job? Where do I sign? He turns around, and he does not know what he just walked away from.",
         "direction": "Narration, then his line, eager. The offer is real, and so is the cost.",
         "status": SCRIPTED},
    ],
    "T7B.3": [
        {"line_id": "T7B.3.1", "speaker": "Aide",
         "text": "Peace, for a price. It would have worked. He says it like a man who has already done the arithmetic.",
         "direction": "Tired, honest. The deal was real, and burning it was a choice.",
         "status": SCRIPTED},
        {"line_id": "T7B.3.2", "speaker": "Aide",
         "text": "He is afraid. That is why he is offering. Fear is the only reason anyone in this building ever offers anything.",
         "direction": "Candid, almost fond of the mayor. Fear, stated plainly, is the whole politics of the city.",
         "status": SCRIPTED},
    ],
})

VO_SCRIPT.update({
    # -- Anchors -------------------------------------------------------
    "A2B.5": [
        {"line_id": "A2B.5.1", "speaker": "Josh",
         "text": "You say it. He looks up, straight through you, and keeps stacking shelves, because tonight has not happened yet.",
         "direction": "Narration. The warning lands on a man who cannot hear it.",
         "status": SCRIPTED},
        {"line_id": "A2B.5.2", "speaker": "Josh",
         "text": "You say nothing. He hums, the same tune he always hummed, and you memorize it, because it is the last time you will hear it.",
         "direction": "Narration, quiet. Watching is its own kind of grief.",
         "status": SCRIPTED},
    ],
    "A3B.4": [
        {"line_id": "A3B.4.1", "speaker": "Josh",
         "text": "You watch. The squad does not enter. Rivers is waiting, for what? You do not know yet, and the night does not tell you.",
         "direction": "Narration, watching. The fixed point holds, and he feels it hold.",
         "status": SCRIPTED},
        {"line_id": "A3B.4.2", "speaker": "Josh",
         "text": "You step back into the garden. The night goes on without you, and that is the hardest part to accept.",
         "direction": "Narration, retreating. Observation is the whole job here, and it hurts.",
         "status": SCRIPTED},
    ],
    "A4B.6": [
        {"line_id": "A4B.6.1", "speaker": "Josh",
         "text": "He nods, like that explains it. It does not. He goes back inside, and the ledger is already gone.",
         "direction": "Narration. The truth is told, and nothing changes, and that is the lesson.",
         "status": SCRIPTED},
        {"line_id": "A4B.6.2", "speaker": "Josh",
         "text": "He does not believe you. But he goes back inside anyway, because there is nowhere else for him to go.",
         "direction": "Narration. The lie is kinder than the truth, and it still does not help.",
         "status": SCRIPTED},
    ],
    # -- Side quests ---------------------------------------------------
    "Q_FAR_CONVOY.B2": [
        {"line_id": "Q_FAR_CONVOY.B2.1", "speaker": "Josh",
         "text": "You take the supplies. The Squad will come looking, and the F.A.R. will eat tonight because of it.",
         "direction": "Narration, decisive. The ambush is a choice with a price, stated plainly.",
         "status": SCRIPTED},
        {"line_id": "Q_FAR_CONVOY.B2.2", "speaker": "Josh",
         "text": "The convoy never arrives. Nobody knows why, and the road stays empty long after you are gone.",
         "direction": "Narration, quiet. Sabotage leaves no one to thank you.",
         "status": SCRIPTED},
    ],
    "Q_HUB_SURVIVORS.B2": [
        {"line_id": "Q_HUB_SURVIVORS.B2.1", "speaker": "Survivor",
         "text": "They stayed, and they hid three families in their basement. She tells you straight, because you asked straight.",
         "direction": "Plain, unadorned. The story is the whole of it, and she does not dress it up.",
         "status": SCRIPTED},
        {"line_id": "Q_HUB_SURVIVORS.B2.2", "speaker": "Survivor",
         "text": "She tells you anyway. Some stories need telling, even when they hurt, and especially when they hurt.",
         "direction": "Gentle, then firm. She has decided this story belongs to someone else now.",
         "status": SCRIPTED},
    ],
    "Q_S0_WITMORE.B3": [
        {"line_id": "Q_S0_WITMORE.B3.1", "speaker": "Witmore",
         "text": "Good. Bring them to Harvard when you can. The papers matter more than the man carrying them.",
         "direction": "Brisk, scholarly. He is already thinking about the equations, not the errand.",
         "status": SCRIPTED},
        {"line_id": "Q_S0_WITMORE.B3.2", "speaker": "Witmore",
         "text": "Time is like paper, Rivers. Do not tear it lightly. He says it like a warning, and like a blessing.",
         "direction": "Measured, grave. The line that names the whole game.",
         "status": SCRIPTED},
    ],
    # -- Historic quests ----------------------------------------------
    "H1B.5": [
        {"line_id": "H1B.5.1", "speaker": "Josh",
         "text": "You step between them. He sees your face, and he will remember it, and so will the Squad.",
         "direction": "Narration, exposed. Intervening costs him his anonymity, and he knows it.",
         "status": SCRIPTED},
        {"line_id": "H1B.5.2", "speaker": "Josh",
         "text": "Ink everywhere. The court is shouting. Cai Lun slips away in the confusion, and nobody sees him go.",
         "direction": "Narration, chaos. The mess is the whole plan, and it works.",
         "status": SCRIPTED},
    ],
    "H2B.5": [
        {"line_id": "H2B.5.1", "speaker": "Josh",
         "text": "You step in. A dagger grazes you, and the assassins see your face, and Lorenzo lives because of it.",
         "direction": "Narration, sharp intake. The graze is the price, and he pays it gladly.",
         "status": SCRIPTED},
        {"line_id": "H2B.5.2", "speaker": "Josh",
         "text": "The bell rings. The crowd surges. Lorenzo is pulled into the sacristy, and the daggers find only air.",
         "direction": "Narration, ringing. The distraction is loud, and loud is what saves him.",
         "status": SCRIPTED},
    ],
    "H5B.5": [
        {"line_id": "H5B.5.1", "speaker": "Josh",
         "text": "You step in. The soldier sees your face, and he hesitates, and the circles hold for one more day.",
         "direction": "Narration, still. The hesitation is everything, and it lasts about a second.",
         "status": SCRIPTED},
        {"line_id": "H5B.5.2", "speaker": "Josh",
         "text": "The sun flashes off the bronze. The soldier blinks, and the moment passes, and Archimedes keeps drawing.",
         "direction": "Narration, bright. A mirror, a sunbeam, and a life, in that order.",
         "status": SCRIPTED},
    ],
})


def _response_speaker(beat_id, line_id, response):
    """The speaker the registry response names, or None. Responses are
    'Name: \"line\"' or narration ('You step in...'). 'The donor' /
    'The leader' style prefixes map to their cast names; 'Detective
    Okafor' maps to 'Okafor'."""
    _MAP = {"leader": "Squad Leader", "donor": "Donor", "clerk": "Clerk",
            "foreman": "Foreman", "driver": "Driver", "aide": "Aide",
            "assistant": "Assistant", "officer": "Officer",
            "medic": "Squad Medic"}
    if ":" not in response:
        return None
    head = response.split(":", 1)[0].strip()
    if not head:
        return None
    # "Ava would have said: ..." — the first word names the speaker.
    first = head.split()[0]
    if first in VO_SPEAKERS:
        return first
    if head.lower() in ("f.a.r. leader", "far leader"):
        return "FAR Leader"
    if len(head.split()) > 3:
        return None
    if head.startswith("The "):
        return _MAP.get(head[4:].strip().lower())
    # A quoted response starting with a name is the speaker; a response
    # that starts with a sentence ("You say it...") has no speaker.
    if head in ("You", "He", "She", "They", "It", "The crowd", "The knife",
                "The bell", "The sun", "Ink", "Scrolls", "Papers", "Steam"):
        return None
    return head.split()[-1]


def scripted_lines():
    """Total scripted lines across all beats."""
    return sum(len(v) for v in VO_SCRIPT.values())


def validate_vo_script():
    """Offline checks. Returns a list of error strings (empty = ok)."""
    from . import accessibility as AC
    from . import audio as AU
    from . import hud as HUD
    errors = []
    lines = AU.vo_lines()
    if len(VO_SCRIPT) < 30:
        errors.append("VO script covers %d beats, expected at least 30" % len(VO_SCRIPT))
    for bid, entries in sorted(VO_SCRIPT.items()):
        if bid not in lines:
            errors.append("VO script names unknown dialogue beat %s" % bid)
            continue
        expected_ids = [e["line_id"] for e in lines[bid]]
        got_ids = [e["line_id"] for e in entries]
        if got_ids != expected_ids:
            errors.append("VO script %s line_ids %s do not match the registry %s"
                          % (bid, got_ids, expected_ids))
        for entry, reg in zip(entries, lines[bid]):
            if entry["speaker"] not in VO_SPEAKERS:
                errors.append("VO line %s speaker %s is not in the cast"
                              % (entry["line_id"], entry["speaker"]))
            # The speaker must agree with the registry response when the
            # response names one; narration lines take the beat speaker
            # or Josh narrating.
            named = _response_speaker(bid, entry["line_id"], reg["response"])
            if named is not None and entry["speaker"] not in (named, named.split()[-1]):
                errors.append("VO line %s speaker %s disagrees with the response (%s)"
                              % (entry["line_id"], entry["speaker"], named))
            if named is None:
                allowed = {AC.SPEAKERS.get(bid), "Josh", "Rivers", "narrator"}
                if entry["speaker"] not in allowed:
                    errors.append("VO line %s narration speaker %s is not the beat speaker"
                                  % (entry["line_id"], entry["speaker"]))
            text = entry["text"]
            words = text.split()
            if not (5 <= len(words) <= 70):
                errors.append("VO line %s is %d words, expected 5..70"
                              % (entry["line_id"], len(words)))
            if not text.rstrip().endswith((".", "!", "?", '."', '!"', '?"')):
                errors.append("VO line %s does not end with sentence punctuation" % entry["line_id"])
            if "—" in text or "—" in entry["direction"]:
                errors.append("VO line %s uses an em dash" % entry["line_id"])
            if "placeholder" in text.lower():
                errors.append("VO line %s still says placeholder" % entry["line_id"])
            if not entry["direction"] or len(entry["direction"]) > 140:
                errors.append("VO line %s has no direction or one over 140 chars" % entry["line_id"])
            if entry["status"] != SCRIPTED:
                errors.append("VO line %s claims a recording exists" % entry["line_id"])
    haystack = " ".join(e["text"] for v in VO_SCRIPT.values() for e in v)
    for banned in HUD.BANNED_BRANDS:
        if banned.lower() in haystack.lower():
            errors.append("VO script mentions banned brand %s" % banned)
    return errors
