"""VO script — full spoken lines for the dialogue beats, scripted not recorded.

What this is: for all 108 dialogue beats, every choice in audio.vo_lines()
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
    "FAR Medic", "FAR Quartermaster", "Checkpoint Guard", "Chemist",
    "Survivor", "Tyler", "John", "Foreman", "Clerk", "Driver", "Aide",
    "Donor", "narrator", "Arsonist", "Tenant", "Waiter", "Watchman",
    "Judge", "Postman", "Neighbour", "Protester", "Sewer Guide",
    "Marcher", "Cashier",
    # Trials / anchors deepening 3 (Nov 21): the seven new
    # morning-after speakers.
    "Mother", "Daughter", "Operator", "Boy", "Mayor", "Regular", "Landlady",
    # Hub deepening 3 (Nov 21, sprint 8 of the second 10): the six new
    # hub quest givers.
    "Sign Painter", "Stallholder", "Bridge Keeper", "Wire-Runner",
    "Shopkeeper", "Archivist",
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


VO_SCRIPT.update({
    # -- Anchors (sprint 3 of 10: VO completion) --
    "A2B.7c": [
        {"line_id": "A2B.7c.1", "speaker": "Josh",
         "text": "You take the spare key from under the mat. It is warm from the sun, and small, and it will still be there in the present, opening a shop that no longer exists.",
         "direction": "Narration, quiet. The key is the whole beat, and he knows it.",
         "status": SCRIPTED},
        {"line_id": "A2B.7c.2", "speaker": "Josh",
         "text": "You leave the key where it is, under the mat, where he left it. Some things are better left where they were, and this is one of them.",
         "direction": "Narration, letting go. He steps back from the door.",
         "status": SCRIPTED},
    ],
    "A4B.7b": [
        {"line_id": "A4B.7b.1", "speaker": "Josh",
         "text": "You tell her the truth. The squad took the ledger, and she nods slowly, like she always knew the paper was the first thing they would take.",
         "direction": "Narration, plain. The truth lands, and she does not argue with it.",
         "status": SCRIPTED},
        {"line_id": "A4B.7b.2", "speaker": "Josh",
         "text": "You tell her the family will be all right. She does not believe you, but she lets you pass, and tonight that is the same thing.",
         "direction": "Narration, gentle. The lie is kinder than the truth here.",
         "status": SCRIPTED},
    ],
})

VO_SCRIPT.update({
    # -- Historic quests (sprint 3 of 10: VO completion) --
    "H10B.5": [
        {"line_id": "H10B.5.1", "speaker": "Josh",
         "text": "You step between Turing and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H10B.5.2", "speaker": "Josh",
         "text": "You scatter the papers, and the quad is covered in numbers. Turing gathers the right ones and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H11B.5": [
        {"line_id": "H11B.5.1", "speaker": "Josh",
         "text": "You step between Gutenberg and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H11B.5.2", "speaker": "Josh",
         "text": "You tip the ink bottle, and the press room goes black. Gutenberg gathers the type and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H12B.5": [
        {"line_id": "H12B.5.1", "speaker": "Josh",
         "text": "You step between Galileo and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H12B.5.2", "speaker": "Josh",
         "text": "You knock over the candle, and darkness fills the corridor. Galileo is led away, safe, in the confusion.",
         "direction": "Narration, dark. The candle is the whole plan.",
         "status": SCRIPTED},
    ],
    "H13B.5": [
        {"line_id": "H13B.5.1", "speaker": "Josh",
         "text": "You step between Florence and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H13B.5.2", "speaker": "Josh",
         "text": "You spill the wash water, and the ward is ankle deep. Florence takes her lamp and walks on in the confusion.",
         "direction": "Narration, wet. The spill is the whole plan.",
         "status": SCRIPTED},
    ],
    "H14B.5": [
        {"line_id": "H14B.5.1", "speaker": "Josh",
         "text": "You step between Rosa and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H14B.5.2", "speaker": "Josh",
         "text": "You drop the shopping bag, and groceries go everywhere. The agent looks away, and Rosa stays in her seat.",
         "direction": "Narration, ordinary. Groceries are the whole plan.",
         "status": SCRIPTED},
    ],
    "H15B.5": [
        {"line_id": "H15B.5.1", "speaker": "Josh",
         "text": "You step between Katherine and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H15B.5.2", "speaker": "Josh",
         "text": "You scatter the calculation sheets, and the office is covered in numbers. Katherine gathers the right sheets and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H16B.5": [
        {"line_id": "H16B.5.1", "speaker": "Josh",
         "text": "You step between Kepler and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H16B.5.2", "speaker": "Josh",
         "text": "You knock the inkwell over, and the study is covered in ink. Kepler gathers the manuscript and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H17B.5": [
        {"line_id": "H17B.5.1", "speaker": "Josh",
         "text": "You step between Mary and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H17B.5.2", "speaker": "Josh",
         "text": "You kick sand across the shore, and the beach is covered in it. Mary wraps the fossil and walks away in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H18B.5": [
        {"line_id": "H18B.5.1", "speaker": "Josh",
         "text": "You step between Darwin and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H18B.5.2", "speaker": "Josh",
         "text": "You let the pigeons out, and the study is full of wings. Darwin gathers the manuscript and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H19B.5": [
        {"line_id": "H19B.5.1", "speaker": "Josh",
         "text": "You step between Newton and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H19B.5.2", "speaker": "Josh",
         "text": "You blow the candle out, and the room goes dark. Newton gathers the manuscript and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H20B.5": [
        {"line_id": "H20B.5.1", "speaker": "Josh",
         "text": "You step between Harriet and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H20B.5.2", "speaker": "Josh",
         "text": "You kick water across the bank, and the riverbank is covered in it. Harriet lowers the lantern and walks away in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H21B.5": [
        {"line_id": "H21B.5.1", "speaker": "Josh",
         "text": "You step between Copernicus and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H21B.5.2", "speaker": "Josh",
         "text": "You scatter the star charts, and the study is covered in paper. Copernicus gathers the manuscript and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H22B.5": [
        {"line_id": "H22B.5.1", "speaker": "Josh",
         "text": "You step between Mendel and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H22B.5.2", "speaker": "Josh",
         "text": "You tip the watering can, and the garden is covered in mud. Mendel gathers his notebook and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H23B.5": [
        {"line_id": "H23B.5.1", "speaker": "Josh",
         "text": "You step between Pasteur and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H23B.5.2", "speaker": "Josh",
         "text": "You knock the glassware over, and the laboratory is covered in broken glass. Pasteur gathers the vials and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H24B.5": [
        {"line_id": "H24B.5.1", "speaker": "Josh",
         "text": "You step between Jane and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H24B.5.2", "speaker": "Josh",
         "text": "You scatter the field notes, and the clearing is covered in paper. Jane gathers her notebook and walks on in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H25B.5": [
        {"line_id": "H25B.5.1", "speaker": "Josh",
         "text": "You step between Rachel and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H25B.5.2", "speaker": "Josh",
         "text": "You scatter the bird counts, and the study is covered in paper. Rachel gathers her manuscript and walks out in the confusion.",
         "direction": "Narration, chaos. The mess is the whole plan.",
         "status": SCRIPTED},
    ],
    "H1B.7b": [
        {"line_id": "H1B.7b.1", "speaker": "Josh",
         "text": "You give Cai Lun your inkstone, and he signs the presentation with it. In the present, it sits in the Lakemont library, and nobody knows whose it was.",
         "direction": "Narration. The gift is small, and the present keeps it.",
         "status": SCRIPTED},
        {"line_id": "H1B.7b.2", "speaker": "Josh",
         "text": "You keep the inkstone. He has his own brush, and he signs with that. The inkstone stays yours, and stays out of history.",
         "direction": "Narration. Some things he keeps for himself.",
         "status": SCRIPTED},
    ],
    "H2B.4": [
        {"line_id": "H2B.4.1", "speaker": "Josh",
         "text": "You warn Lorenzo. He listens, and he lives, and that was the job. The rest of the night is not yours to fix.",
         "direction": "Narration, relieved. The warning landed in time.",
         "status": SCRIPTED},
        {"line_id": "H2B.4.2", "speaker": "Josh",
         "text": "You warn Giuliano. He nods, and history takes him anyway, because that was never the Squad's doing, and it was never yours to stop.",
         "direction": "Narration, heavy. Some deaths are not the mission.",
         "status": SCRIPTED},
    ],
    "H3B.5": [
        {"line_id": "H3B.5.1", "speaker": "Josh",
         "text": "You block the stairs and face the assassins. They see your face, and they will remember it, and so will the man behind them.",
         "direction": "Narration, exposed. Blocking the stairs is the whole plan.",
         "status": SCRIPTED},
        {"line_id": "H3B.5.2", "speaker": "Josh",
         "text": "You knock over the lanterns, and smoke and shouting fill the inn. Ryoma slips out the back in the confusion.",
         "direction": "Narration, smoke. The lanterns are the whole plan.",
         "status": SCRIPTED},
    ],
    "H3B.7b": [
        {"line_id": "H3B.7b.1", "speaker": "Josh",
         "text": "You copy Ryoma's letter and take the copy with you. In the present, the archive has two letters from Ryoma, not one, and nobody can say why.",
         "direction": "Narration. The copy is small, and the present keeps it.",
         "status": SCRIPTED},
        {"line_id": "H3B.7b.2", "speaker": "Josh",
         "text": "You leave the letter where it is. It is his, not yours. Some futures you carry, and some you leave where they were written.",
         "direction": "Narration. Leaving it is also a choice.",
         "status": SCRIPTED},
    ],
    "H4B.4": [
        {"line_id": "H4B.4.1", "speaker": "Josh",
         "text": "You speak to Imhotep and tell him someone wants him dead. He looks up from his plan, once, and says the plan must outlive him.",
         "direction": "Narration. The plan is the answer, and he knows it.",
         "status": SCRIPTED},
        {"line_id": "H4B.4.2", "speaker": "Josh",
         "text": "You warn the overseer, and he doubles the guard at the gate. Imhotep does not look up. The guard is enough.",
         "direction": "Narration. The guard is the whole plan, and it works.",
         "status": SCRIPTED},
    ],
    "H4B.5": [
        {"line_id": "H4B.5.1", "speaker": "Josh",
         "text": "You step between Imhotep and the blade. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H4B.5.2", "speaker": "Josh",
         "text": "You tip the limestone block, and stone crashes, and dust fills the site. Imhotep walks away in the confusion.",
         "direction": "Narration, dust. The block is the whole plan.",
         "status": SCRIPTED},
    ],
    "H5B.4": [
        {"line_id": "H5B.4.1", "speaker": "Josh",
         "text": "You speak to him and tell him the soldier is coming. He says not to disturb his circles, and then, quieter, he says thank you.",
         "direction": "Narration. The circles matter more than the warning.",
         "status": SCRIPTED},
        {"line_id": "H5B.4.2", "speaker": "Josh",
         "text": "You say nothing and let him finish his circles. He draws, and the sand holds his circles a little longer.",
         "direction": "Narration, still. Saying nothing is also a choice.",
         "status": SCRIPTED},
    ],
    "H5B.7b": [
        {"line_id": "H5B.7b.1", "speaker": "Josh",
         "text": "You take a rubbing of the circles and press paper to the sand. In the present, the library has Archimedes' circles, drawn twice, and nobody knows how.",
         "direction": "Narration. The rubbing is small, and the present keeps it.",
         "status": SCRIPTED},
        {"line_id": "H5B.7b.2", "speaker": "Josh",
         "text": "You leave the circles untouched. They are his. The tide of history will take them, but not today, and not by you.",
         "direction": "Narration. Leaving them is also a choice.",
         "status": SCRIPTED},
    ],
    "H6B.5": [
        {"line_id": "H6B.5.1", "speaker": "Josh",
         "text": "You step between Hypatia and the mob. The mob sees your face, and the Squad's man sees it too.",
         "direction": "Narration, exposed. The mob is the danger, and the Squad is watching.",
         "status": SCRIPTED},
        {"line_id": "H6B.5.2", "speaker": "Josh",
         "text": "You knock over the scroll cart, and paper goes everywhere. The crowd stops to pick it up, and Hypatia slips inside.",
         "direction": "Narration, paper. The scrolls are the whole plan.",
         "status": SCRIPTED},
    ],
    "H7B.5": [
        {"line_id": "H7B.5.1", "speaker": "Josh",
         "text": "You step between Leonardo and the patron's man. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H7B.5.2", "speaker": "Josh",
         "text": "You tip the easel, and paint and turpentine go everywhere. The workshop is a mess, and Leonardo walks out in the confusion, sketches under his arm.",
         "direction": "Narration, paint. The easel is the whole plan.",
         "status": SCRIPTED},
    ],
    "H8B.5": [
        {"line_id": "H8B.5.1", "speaker": "Josh",
         "text": "You step between Ada and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H8B.5.2", "speaker": "Josh",
         "text": "You knock over the inkwell, and ink goes everywhere. The notes are safe, the desk is not, and Ada gathers her Notes and walks out in the confusion.",
         "direction": "Narration, ink. The inkwell is the whole plan.",
         "status": SCRIPTED},
    ],
    "H9B.5": [
        {"line_id": "H9B.5.1", "speaker": "Josh",
         "text": "You step between Marie and the agent. He sees your face, and he will remember it, and so will the man behind him.",
         "direction": "Narration, exposed. Intervening costs him his anonymity.",
         "status": SCRIPTED},
        {"line_id": "H9B.5.2", "speaker": "Josh",
         "text": "You drop the crucible, and steam fills the shed. Marie takes the samples and walks out in the confusion.",
         "direction": "Narration, steam. The crucible is the whole plan.",
         "status": SCRIPTED},
    ],
})

VO_SCRIPT.update({
    # -- Josh arc (sprint 3 of 10: VO completion) --
    "J09.1a": [
        {"line_id": "J09.1a.1", "speaker": "Josh",
         "text": "Not now, Charlie. We are not okay yet. Dylan is right, and you know he is right, so let him have this one.",
         "direction": "Josh, siding with Dylan. Firm, not cruel.",
         "status": SCRIPTED},
        {"line_id": "J09.1a.2", "speaker": "Josh",
         "text": "Let him joke. It is the only normal thing left in this room, and we could all use one normal thing.",
         "direction": "Josh, backing Charlie. Lighter, a little tired.",
         "status": SCRIPTED},
    ],
    "J10.3a": [
        {"line_id": "J10.3a.1", "speaker": "Rivers",
         "text": "Good. The car matters. The car is the whole plan, and nobody takes it, not tonight, not ever.",
         "direction": "Rivers, gripping the door. The promise steadies him.",
         "status": SCRIPTED},
        {"line_id": "J10.3a.2", "speaker": "Rivers",
         "text": "Then drive. Drive like the war depends on it, because it does, and do not stop for anything.",
         "direction": "Rivers, letting go. The order is the trust.",
         "status": SCRIPTED},
    ],
    "J12.1a": [
        {"line_id": "J12.1a.1", "speaker": "Dylan",
         "text": "After. If there is an after. You almost told him, and the van is coming, and after is all you have left.",
         "direction": "Dylan, holding it back. He wants to tell him and cannot.",
         "status": SCRIPTED},
        {"line_id": "J12.1a.2", "speaker": "Dylan",
         "text": "After. You hold onto that word like a rope, and it holds, because it has to.",
         "direction": "Dylan, agreeing. The word is a promise now.",
         "status": SCRIPTED},
    ],
    "J13.1": [
        {"line_id": "CE_far_yard_holdout_1", "speaker": "Josh",
         "text": "On your left, two of them. Stay low, and do not move until I say.",
         "direction": "Bark, urgent, whispered. The holdout is starting.",
         "status": SCRIPTED},
        {"line_id": "CE_far_yard_holdout_2", "speaker": "Josh",
         "text": "Hold the door. Hold the door. Do not let them through, whatever you hear on the other side.",
         "direction": "Bark, repeated, steady. The door is the whole fight.",
         "status": SCRIPTED},
    ],
    "J13.3a": [
        {"line_id": "J13.3a.1", "speaker": "Squad Leader",
         "text": "Nobody knows that date. Nobody alive. So either you are a ghost, or you are the real thing, and I do not like either answer.",
         "direction": "Squad Leader, the knife going away. He is listening now.",
         "status": SCRIPTED},
        {"line_id": "J13.3a.2", "speaker": "Squad Leader",
         "text": "They do. That is strange. My own crew does not trust me that fast, and they trust you.",
         "direction": "Squad Leader, looking at the crew. The proof is standing right there.",
         "status": SCRIPTED},
    ],
    "J14.2a": [
        {"line_id": "J14.2a.1", "speaker": "Josh",
         "text": "He tells you about his brother. He climbed the wall in S2, back when the wall was not there, and the city took him for it.",
         "direction": "Narration. The guide trusts him with the one story that matters.",
         "status": SCRIPTED},
        {"line_id": "J14.2a.2", "speaker": "Josh",
         "text": "He tells you why he stays down here. Down here, the city cannot rewrite him. The water remembers what the streets forget.",
         "direction": "Narration. The sewers are the only honest place left.",
         "status": SCRIPTED},
    ],
    "J15.3": [
        {"line_id": "CE_campus_hall_clear_1", "speaker": "Josh",
         "text": "Hall is clear. Go, now. Do not run, just walk, and do not look back.",
         "direction": "Bark, quick, quiet. The window is open.",
         "status": SCRIPTED},
        {"line_id": "CE_campus_hall_clear_2", "speaker": "Josh",
         "text": "Wait. Footsteps. Hold where you are, and breathe, and wait for them to pass.",
         "direction": "Bark, hushed. The footsteps are right outside.",
         "status": SCRIPTED},
    ],
    "J15.3a": [
        {"line_id": "J15.3a.1", "speaker": "Ava",
         "text": "Violet and mint. Remember that. Remember me like that, not like this, not over a radio in a war.",
         "direction": "Ava, over comms, soft. She is saying goodbye and she knows it.",
         "status": SCRIPTED},
        {"line_id": "J15.3a.2", "speaker": "Ava",
         "text": "I am here. I am right here. Just keep talking, and I will keep answering, as long as you need.",
         "direction": "Ava, over comms, steady. She is holding the line for both of them.",
         "status": SCRIPTED},
    ],
    "J16.1a": [
        {"line_id": "CE_spider_upper_sweep_1", "speaker": "Josh",
         "text": "It is looking at the floor. Stay up high, and move slow, and it will never see you.",
         "direction": "Bark, whispered. The spider is right below them.",
         "status": SCRIPTED},
    ],
    "J17.1a": [
        {"line_id": "J17.1a.1", "speaker": "Rivers",
         "text": "She coughed. I told her it was nothing. It was never nothing, and I knew it even then.",
         "direction": "Rivers, breaking. The memory is the one he buried deepest.",
         "status": SCRIPTED},
        {"line_id": "J17.1a.2", "speaker": "Rivers",
         "text": "She wrote it. I just said it. I never told her it was hers, and I have carried that for ten years.",
         "direction": "Rivers, quiet. The speech was never his.",
         "status": SCRIPTED},
    ],
    "J18.2a": [
        {"line_id": "J18.2a.1", "speaker": "Dylan",
         "text": "They died in the first year. I never said it out loud until now, and now that I have, I cannot take it back.",
         "direction": "Dylan, finally telling it. The words come slow.",
         "status": SCRIPTED},
        {"line_id": "J18.2a.2", "speaker": "Dylan",
         "text": "You said after. This is after. So here it is, all of it, and thank you for waiting.",
         "direction": "Dylan, trusting him. After has finally arrived.",
         "status": SCRIPTED},
    ],
    "J19.3a": [
        {"line_id": "J19.3a.1", "speaker": "Charlie",
         "text": "See? Still funny. Even now. Especially now. Somebody has to be, and it might as well be me.",
         "direction": "Charlie, laughing through it. The joke is the brave part.",
         "status": SCRIPTED},
        {"line_id": "J19.3a.2", "speaker": "Charlie",
         "text": "I know. But if we are done, it was a good run, huh? It was a good run, Josh. It really was.",
         "direction": "Charlie, quieter now. He means every word.",
         "status": SCRIPTED},
    ],
    "J9B.1a": [
        {"line_id": "CE_market_crossing_1", "speaker": "Josh",
         "text": "Patrol is coming back. Crate, drop it on my mark. Three, two, one, mark.",
         "direction": "Bark, timed. The crate is the whole ambush.",
         "status": SCRIPTED},
    ],
    "JE.8": [
        {"line_id": "JE.8.1", "speaker": "Josh",
         "text": "You say hello, because you are not hiding anymore. They say they know you, that they were there, in the past, and they remember the face.",
         "direction": "Narration. The epilogue walk, and a stranger who remembers.",
         "status": SCRIPTED},
        {"line_id": "JE.8.2", "speaker": "Josh",
         "text": "You keep walking. Some faces are better left unknown, and the stranger watches you go and says nothing.",
         "direction": "Narration. He lets the moment pass.",
         "status": SCRIPTED},
    ],
})

VO_SCRIPT.update({
    # -- Hub deepening 2 (Nov 21, sprint 6 of 10): six tone-only
    # dialogue beats, one per new hub quest. Same shape as the other
    # side-quest entries: Josh narrates the pick, 2 lines each.
    "Q_S0_GALA.B5": [
        {"line_id": "Q_S0_GALA.B5.1", "speaker": "Josh",
         "text": "You ask her what the night was like, from the inside, and she says it was the best night of his life, and she ran it, and she was proud of it.",
         "direction": "Narration. She ran the gala, and she does not know it was the last good night.",
         "status": SCRIPTED},
        {"line_id": "Q_S0_GALA.B5.2", "speaker": "Josh",
         "text": "You thank her. The gala was perfect, and she knows it, and nobody says that to the person who ran it.",
         "direction": "Narration. The thank-you lands, because nobody else thought to say it.",
         "status": SCRIPTED},
    ],
    "Q_S1_FERRY.B5": [
        {"line_id": "Q_S1_FERRY.B5.1", "speaker": "Josh",
         "text": "You ask him what the river remembers, and he says every boat, even the ones that never sailed.",
         "direction": "Narration. The river keeps what the timeline drops.",
         "status": SCRIPTED},
        {"line_id": "Q_S1_FERRY.B5.2", "speaker": "Josh",
         "text": "You pay him double. The crossing is worth it, and he takes it, and he counts the tide twice.",
         "direction": "Narration. The fare is paid, twice over, and the ferry is coming.",
         "status": SCRIPTED},
    ],
    "Q_S2_SHELTER.B5": [
        {"line_id": "Q_S2_SHELTER.B5.1", "speaker": "Josh",
         "text": "You ask him how he keeps going, and he says somebody has to bury the dead. The names change. The work does not.",
         "direction": "Narration. The chaplain is not surprised by anything, and that is the point.",
         "status": SCRIPTED},
        {"line_id": "Q_S2_SHELTER.B5.2", "speaker": "Josh",
         "text": "You thank him. The shelter is the only warm room in Lakemont, and he says, then keep it warm, because that is the whole job.",
         "direction": "Narration. The thank-you is the job, and the job is the thank-you.",
         "status": SCRIPTED},
    ],
    "Q_S3_PRINT.B5": [
        {"line_id": "Q_S3_PRINT.B5.1", "speaker": "Josh",
         "text": "You ask him why he keeps printing when the Squad burns the pages, and he says the wall comes down one page at a time, and somebody has to print them.",
         "direction": "Narration. The press is loud, and the truth is louder.",
         "status": SCRIPTED},
        {"line_id": "Q_S3_PRINT.B5.2", "speaker": "Josh",
         "text": "You offer to run the press with him, and he hands you the lever. Slow, he says. The ink is patient. Be patient too.",
         "direction": "Narration. He is teaching you the press, one lever pull at a time.",
         "status": SCRIPTED},
    ],
    "Q_S4_WINDOW.B5": [
        {"line_id": "Q_S4_WINDOW.B5.1", "speaker": "Josh",
         "text": "You ask her what she is waiting for, and she says her husband. He has been in the basement for three days.",
         "direction": "Narration. She is waiting, not hiding, and the window is her post.",
         "status": SCRIPTED},
        {"line_id": "Q_S4_WINDOW.B5.2", "speaker": "Josh",
         "text": "You promise her the food will keep coming, and she says, then I will keep watching. Somebody has to watch.",
         "direction": "Narration. The promise is small, and it is everything.",
         "status": SCRIPTED},
    ],
    "Q_S5_LIBRARY.B5": [
        {"line_id": "Q_S5_LIBRARY.B5.1", "speaker": "Josh",
         "text": "You ask her where the impossible pages come from, and she says she files them. She does not ask. The shelves keep growing backwards.",
         "direction": "Narration. The librarian files the impossible, and does not flinch.",
         "status": SCRIPTED},
        {"line_id": "Q_S5_LIBRARY.B5.2", "speaker": "Josh",
         "text": "You thank her. The library is whole again, and she says, then read something. A whole library is no good unread.",
         "direction": "Narration. The library is whole, and the invitation is open.",
         "status": SCRIPTED},
    ],
})
# NOTE: the update above is the second VO_SCRIPT.update in this file
# (the first holds the original 40 beats). It is kept separate so the
# hub-deepening-2 lines stay attributable to their sprint.
VO_SCRIPT.update({
    # Hub deepening 3 (Nov 21, sprint 8 of the second 10): the six new
    # B5 dialogues, 2 lines each, scripted — no recording yet.
    "Q_S0_BANNERS.B5": [
        {"line_id": "Q_S0_BANNERS.B5.1", "speaker": "Sign Painter",
         "text": "Why gold? Because gold is the colour of a city that believes. Paint it any other colour and it is just cloth.",
         "direction": "Proud, brush in hand. He has painted this city for thirty years.",
         "status": SCRIPTED},
        {"line_id": "Q_S0_BANNERS.B5.2", "speaker": "Sign Painter",
         "text": "Thank you. Nobody thanks the man who paints the banners.",
         "direction": "Surprised, then warm. The thanks lands harder than the gold.",
         "status": SCRIPTED},
    ],
    "Q_S1_MARKET.B5": [
        {"line_id": "Q_S1_MARKET.B5.1", "speaker": "Stallholder",
         "text": "Yesterday's bread, today's price. That is the haggle.",
         "direction": "Laughing, weighing the bread. The haggle is the whole ritual.",
         "status": SCRIPTED},
        {"line_id": "Q_S1_MARKET.B5.2", "speaker": "Stallholder",
         "text": "Then the market stays open. That is the whole deal.",
         "direction": "Firm, counting the coins. The market is worth keeping open.",
         "status": SCRIPTED},
    ],
    "Q_S2_BRIDGE.B5": [
        {"line_id": "Q_S2_BRIDGE.B5.1", "speaker": "Bridge Keeper",
         "text": "For the river. And for anyone crossing it after dark. That is everybody, some nights.",
         "direction": "Quiet, looking at the lamp. The river is below him, and so is the city.",
         "status": SCRIPTED},
        {"line_id": "Q_S2_BRIDGE.B5.2", "speaker": "Bridge Keeper",
         "text": "Careful. The steps are older than both of us.",
         "direction": "Handing over the oil can. The steps creak under both of them.",
         "status": SCRIPTED},
    ],
    "Q_S3_WIRE.B5": [
        {"line_id": "Q_S3_WIRE.B5.1", "speaker": "Wire-Runner",
         "text": "Then it is yours. Quiet feet. The sweep hears everything.",
         "direction": "Low, urgent, handing over the wire. The sweep is coming up the street.",
         "status": SCRIPTED},
        {"line_id": "Q_S3_WIRE.B5.2", "speaker": "Wire-Runner",
         "text": "Then watch. A wire is only as safe as its watcher.",
         "direction": "Nodding at the street. The watcher is the whole plan.",
         "status": SCRIPTED},
    ],
    "Q_S4_SHOP.B5": [
        {"line_id": "Q_S4_SHOP.B5.1", "speaker": "Shopkeeper",
         "text": "Then it stays open. One more night is everything, some weeks.",
         "direction": "Ringing up the candles. One more night is the whole business.",
         "status": SCRIPTED},
        {"line_id": "Q_S4_SHOP.B5.2", "speaker": "Shopkeeper",
         "text": "Then I will hold you to it. Come back whole, and I will still be here.",
         "direction": "Steady, looking him in the eye. The promise is the real sale.",
         "status": SCRIPTED},
    ],
    "Q_S5_ARCHIVE.B5": [
        {"line_id": "Q_S5_ARCHIVE.B5.1", "speaker": "Archivist",
         "text": "The ledger remembers the city before the wall. Nobody else does. That is why it is here.",
         "direction": "Quiet, shelving the ledger. The archive remembers what the city forgot.",
         "status": SCRIPTED},
        {"line_id": "Q_S5_ARCHIVE.B5.2", "speaker": "Archivist",
         "text": "The file remembers a fire. And a boy who was saved from it. That is all it says. That is enough.",
         "direction": "Closing the file. Some stories are short because they do not need to be long.",
         "status": SCRIPTED},
    ],
})
VO_SCRIPT.update({
    "Q_FAR_POSTERS.B5": [
        {"line_id": "Q_FAR_POSTERS.B5.1", "speaker": "Josh",
         "text": "You tell him the truth. The posters worked, and the city saw, and he grins, because that was the whole point.",
         "direction": "Narration. The truth is good news for once.",
         "status": SCRIPTED},
        {"line_id": "Q_FAR_POSTERS.B5.2", "speaker": "Josh",
         "text": "You tell him to keep printing. The wall comes down one poster at a time, and the press is already warm.",
         "direction": "Narration. The work is not done, and that is fine.",
         "status": SCRIPTED},
    ],
    "Q_FAR_WALL.B5": [
        {"line_id": "Q_FAR_WALL.B5.1", "speaker": "Josh",
         "text": "You tell them the truth. The wall is not the city, and the crowd cheers, because the truth, said plainly, is the whole speech.",
         "direction": "Narration. Plain truth, and a crowd that needed to hear it.",
         "status": SCRIPTED},
        {"line_id": "Q_FAR_WALL.B5.2", "speaker": "Josh",
         "text": "You tell them to hold. No charge, no run, just hold, and the crowd holds, because calm, said plainly, is also the whole speech.",
         "direction": "Narration. Holding is harder than charging, and they do it.",
         "status": SCRIPTED},
    ],
    "Q_HUB_RECRUIT.B2": [
        {"line_id": "Q_HUB_RECRUIT.B2.1", "speaker": "Josh",
         "text": "You tell them the truth. The city is theirs, and the wall is not, and the crowd cheers, because it is true.",
         "direction": "Josh, to the crowd. Plain, loud, and true.",
         "status": SCRIPTED},
        {"line_id": "Q_HUB_RECRUIT.B2.2", "speaker": "Josh",
         "text": "You tell them what comes after. A city without the wall, and the crowd cheers, because hope, said plainly, is also the whole speech.",
         "direction": "Josh, to the crowd. He is painting the after for them.",
         "status": SCRIPTED},
    ],
    "Q_LAB_CAMPUS.B5": [
        {"line_id": "Q_LAB_CAMPUS.B5.1", "speaker": "Josh",
         "text": "You ask her what the records were for, and she says they tested on us. The names are the proof, and she has them all.",
         "direction": "Narration. The records say what the lab did, in its own words.",
         "status": SCRIPTED},
        {"line_id": "Q_LAB_CAMPUS.B5.2", "speaker": "Josh",
         "text": "You ask her to leave with you, because the Squad will come for the archive. She says she knows, and that on paper, she is already gone.",
         "direction": "Narration. She was ready to vanish before he asked.",
         "status": SCRIPTED},
    ],
    "Q_LAB_COURIER.B5": [
        {"line_id": "Q_LAB_COURIER.B5.1", "speaker": "Josh",
         "text": "You pay the doorman. He saw the flash, and he takes the money, and he forgets the lab door exists.",
         "direction": "Narration. The bribe works because nobody here wants a scene.",
         "status": SCRIPTED},
        {"line_id": "Q_LAB_COURIER.B5.2", "speaker": "Josh",
         "text": "You warn him. The Squad is coming for the lab next, and he nods, and he will not be at the door tonight.",
         "direction": "Narration. The warning is the kinder choice, and he takes it.",
         "status": SCRIPTED},
    ],
    "Q_LAB_GHOST.B5": [
        {"line_id": "Q_LAB_GHOST.B5.1", "speaker": "Witmore",
         "text": "Then it is real. Bring it to me, and do not tell anyone else what you found.",
         "direction": "Witmore, quiet, urgent. The prototype changes everything.",
         "status": SCRIPTED},
        {"line_id": "Q_LAB_GHOST.B5.2", "speaker": "Witmore",
         "text": "Then do not switch it on. Bring it to me, off. It hums like the substation, and it should not, and I need to see it cold.",
         "direction": "Witmore, careful. The hum is the warning, and he hears it.",
         "status": SCRIPTED},
    ],
    "Q_LAB_HARBOR.B5": [
        {"line_id": "Q_LAB_HARBOR.B5.1", "speaker": "Josh",
         "text": "You pay the dockworker. He saw you, and he takes the money, and he forgets the pier lab exists.",
         "direction": "Narration. The bribe works because nobody here wants a scene.",
         "status": SCRIPTED},
        {"line_id": "Q_LAB_HARBOR.B5.2", "speaker": "Josh",
         "text": "You warn him. The Squad is coming for the pier next, and he nods, and he will not be on the pier tonight.",
         "direction": "Narration. The warning is the kinder choice, and he takes it.",
         "status": SCRIPTED},
    ],
    "Q_LAB_MEDIC.B5": [
        {"line_id": "Q_LAB_MEDIC.B5.1", "speaker": "Josh",
         "text": "You thank her. She let the medic out, and that took more courage than the escape, and she says somebody had to.",
         "direction": "Narration. Gratitude, said plainly, to someone who earned it.",
         "status": SCRIPTED},
        {"line_id": "Q_LAB_MEDIC.B5.2", "speaker": "Josh",
         "text": "You warn her. The Squad will come for the ward next, and she nods, and on paper, she is already gone.",
         "direction": "Narration. She was ready to vanish before he asked.",
         "status": SCRIPTED},
    ],
    "Q_S0_INVESTOR.B2": [
        {"line_id": "Q_S0_INVESTOR.B2.1", "speaker": "Investor",
         "text": "Three million orders. I want in. Do not make me ask twice, Rivers, because I will not.",
         "direction": "Investor, on the phone. The money is already moving.",
         "status": SCRIPTED},
        {"line_id": "Q_S0_INVESTOR.B2.2", "speaker": "Josh",
         "text": "You let the call go to voicemail. The investor calls back within the hour. They always do.",
         "direction": "Narration. The call was never the point; the callback is.",
         "status": SCRIPTED},
    ],
    "Q_S0_TIPLINE.B1": [
        {"line_id": "Q_S0_TIPLINE.B1.1", "speaker": "Josh",
         "text": "You call the tip line. A voice on the line says News 11 tip line, talk, and you talk.",
         "direction": "Narration. The tip is out, and it cannot be taken back.",
         "status": SCRIPTED},
        {"line_id": "Q_S0_TIPLINE.B1.2", "speaker": "Josh",
         "text": "You wait and listen to the news first. The news repeats the same two faces, and you already know them.",
         "direction": "Narration. He already knows the story the news is telling.",
         "status": SCRIPTED},
    ],
    "Q_S1A_FAMILIES.B2": [
        {"line_id": "Q_S1A_FAMILIES.B2.1", "speaker": "Josh",
         "text": "You listen to her story. She tells you about the fire, and the stranger in the smoke, and you do not interrupt once.",
         "direction": "Narration. Listening is the whole job here.",
         "status": SCRIPTED},
        {"line_id": "Q_S1A_FAMILIES.B2.2", "speaker": "Josh",
         "text": "You ask her about the community center, and she says it never existed. In this timeline, it never had to.",
         "direction": "Narration. The erased thing, named, and gone.",
         "status": SCRIPTED},
    ],
    "Q_S3_CARAVAN.B2": [
        {"line_id": "Q_S3_CARAVAN.B2.1", "speaker": "FAR Commander",
         "text": "The supplies are ours. The caravan will be missed, and the F.A.R. will eat tonight because of it.",
         "direction": "FAR Commander, taking the supplies. The raid feeds people.",
         "status": SCRIPTED},
        {"line_id": "Q_S3_CARAVAN.B2.2", "speaker": "FAR Commander",
         "text": "The caravan goes through. Nobody knows you were there, and that is the point. We do not take what we do not need.",
         "direction": "FAR Commander, letting it pass. Restraint is also a choice.",
         "status": SCRIPTED},
    ],
    # -- Lab / FAR deepening 2: the five new dialogue beats --
    "Q_HUB_RECRUIT.B5": [
        {"line_id": "Q_HUB_RECRUIT.B5.1", "speaker": "FAR Commander",
         "text": "The banner is yours. Carry it at the front, and say nothing, and the march will follow it.",
         "direction": "FAR Commander, handing over the banner. The march follows the cloth, not the speech.",
         "status": SCRIPTED},
        {"line_id": "Q_HUB_RECRUIT.B5.2", "speaker": "FAR Commander",
         "text": "Then speak. The wall is not the city, and they are listening, so say it plainly.",
         "direction": "FAR Commander, handing over the megaphone. Trust-gated: only offered at FAR trust 2 or more.",
         "status": SCRIPTED},
    ],
    "Q_HUB_RESCUE.B5": [
        {"line_id": "Q_HUB_RESCUE.B5.1", "speaker": "FAR Medic",
         "text": "Then we carry together. That is the whole job, and it does not get lighter, so we share it.",
         "direction": "FAR Medic, steady, hands already full. Carrying is the job.",
         "status": SCRIPTED},
        {"line_id": "Q_HUB_RESCUE.B5.2", "speaker": "FAR Medic",
         "text": "Then you lead. I will follow, and the line will hold, because somebody has to be seen holding it.",
         "direction": "FAR Medic, looking at you a long moment. Trust-gated: only offered at FAR trust 3 or more.",
         "status": SCRIPTED},
    ],
    "Q_S3_CARAVAN.B5": [
        {"line_id": "Q_S3_CARAVAN.B5.1", "speaker": "FAR Quartermaster",
         "text": "Then it is ours, twice counted. The caravan will be missed twice, and we will eat twice because of it.",
         "direction": "FAR Quartermaster, counting it twice. The second run feeds people too.",
         "status": SCRIPTED},
        {"line_id": "Q_S3_CARAVAN.B5.2", "speaker": "FAR Quartermaster",
         "text": "The road is worth more than the run. Write it down, and we can use it without the risk.",
         "direction": "FAR Quartermaster, writing the route down. Restraint, counted like supplies.",
         "status": SCRIPTED},
    ],
    "Q_S3_CHECKPOINT.B5": [
        {"line_id": "Q_S3_CHECKPOINT.B5.1", "speaker": "Checkpoint Guard",
         "text": "He takes it, and looks away. The checkpoint is open for tonight, and nobody saw a thing.",
         "direction": "Checkpoint Guard, tired, taking the money. The bribe works because he is tired.",
         "status": SCRIPTED},
        {"line_id": "Q_S3_CHECKPOINT.B5.2", "speaker": "Checkpoint Guard",
         "text": "He talks, and by the end of it he is waving you through like an old friend. The checkpoint is a job, not a cause.",
         "direction": "Checkpoint Guard, talking himself into waving you through. Tired men talk.",
         "status": SCRIPTED},
    ],
    "Q_LAB_SEWER.B3": [
        {"line_id": "Q_LAB_SEWER.B3.1", "speaker": "Chemist",
         "text": "The same thing they make upstairs, only wetter. You do not want to know, and I do not want to tell you.",
         "direction": "Chemist, quiet, in the dark under Riverside. He tells you anyway.",
         "status": SCRIPTED},
        {"line_id": "Q_LAB_SEWER.B3.2", "speaker": "Chemist",
         "text": "Then I will not be here, and neither will the sample. The Squad comes for the sewer lab next, and I know it.",
         "direction": "Chemist, nodding, already packing. The warning is the kinder choice.",
         "status": SCRIPTED},
    ],
})

VO_SCRIPT.update({
    # -- Rescue anchors (sprint 3 of 10: VO completion) --
    "R1B.2": [
        {"line_id": "R1B.2.1", "speaker": "Josh",
         "text": "You warn him. The Death Squad is coming for him, and the scholar believes you, and he packs his charts and follows you.",
         "direction": "Narration. The warning lands, and the rescue works.",
         "status": SCRIPTED},
        {"line_id": "R1B.2.2", "speaker": "Josh",
         "text": "You say nothing and let him finish his charts. The rescue still works, but nobody will remember it, not even him.",
         "direction": "Narration. A rescue nobody remembers is still a rescue.",
         "status": SCRIPTED},
    ],
    "R2B.2": [
        {"line_id": "R2B.2.1", "speaker": "Josh",
         "text": "You warn the camp. The Death Squad is hunting the boy, and the camp believes you, and they hide him and keep him quiet.",
         "direction": "Narration. The camp moves fast, and the boy stays hidden.",
         "status": SCRIPTED},
        {"line_id": "R2B.2.2", "speaker": "Josh",
         "text": "You say nothing and let the camp sleep. The rescue still works, but nobody will remember it, not even the boy.",
         "direction": "Narration. Silence, and a rescue that leaves no trace.",
         "status": SCRIPTED},
    ],
})

VO_SCRIPT.update({
    # -- Rivers interludes (sprint 3 of 10: VO completion) --
    "RV1B.3": [
        {"line_id": "RV1B.3.1", "speaker": "Rivers",
         "text": "Give the order. The Squad goes out tonight, and the aide writes it down, and the Death Squad exists now, because you said so.",
         "direction": "Rivers, giving the order. The words are the whole crime.",
         "status": SCRIPTED},
        {"line_id": "RV1B.3.2", "speaker": "Rivers",
         "text": "Hold the order. Not yet, not tonight. The aide waits, and the order stays in your mouth, unsaid, for tonight.",
         "direction": "Rivers, holding it. One night of restraint, and it will not last.",
         "status": SCRIPTED},
    ],
    "RV2B.2": [
        {"line_id": "RV2B.2.1", "speaker": "Rivers",
         "text": "Sign the ruling. The wall becomes law, and you tell yourself it is protection, and you almost believe it.",
         "direction": "Rivers, signing. The pen is heavier than it looks.",
         "status": SCRIPTED},
        {"line_id": "RV2B.2.2", "speaker": "Rivers",
         "text": "Refuse to sign. Let the ruling wait on the desk, unsigned, while the wall stands anyway, and you watch it stand.",
         "direction": "Rivers, refusing. The refusal changes nothing, and he knows it.",
         "status": SCRIPTED},
    ],
    "RV3B.4": [
        {"line_id": "RV3B.4.1", "speaker": "Rivers",
         "text": "Wait in the garden. Let the ambush happen as planned, while the garden is quiet, and the door is about to open.",
         "direction": "Rivers, waiting. The garden is the calm before the worst of it.",
         "status": SCRIPTED},
        {"line_id": "RV3B.4.2", "speaker": "Rivers",
         "text": "Go in now. Be in the house when it happens, while the house is dark, and you are in it, and the door is about to open.",
         "direction": "Rivers, going in. He cannot watch from outside.",
         "status": SCRIPTED},
    ],
    "RV4B.3": [
        {"line_id": "RV4B.3.1", "speaker": "Rivers",
         "text": "Record the message. Let whoever finds this hear it, in your voice, calm, so they will know what you were trying to do.",
         "direction": "Rivers, recording. The message is for someone he will never meet.",
         "status": SCRIPTED},
        {"line_id": "RV4B.3.2", "speaker": "Rivers",
         "text": "Burn the letter. Let no one read it, while the paper curls, and the words are gone. Some things are only for her.",
         "direction": "Rivers, burning it. The letter was never for anyone else.",
         "status": SCRIPTED},
    ],
    "RV5B.3": [
        {"line_id": "RV5B.3.1", "speaker": "Rivers",
         "text": "Sign the crackdown. The curfew becomes a sweep, and the sweep starts at dawn, and you tell yourself it is order, and you almost believe it.",
         "direction": "Rivers, signing. The pen is heavier than it looks.",
         "status": SCRIPTED},
        {"line_id": "RV5B.3.2", "speaker": "Rivers",
         "text": "Delay the crackdown. Hold the orders for one more night, while the city gets one more quiet night, and the desk keeps what you would not sign.",
         "direction": "Rivers, delaying it. One more quiet night, bought with a signature withheld.",
         "status": SCRIPTED},
    ],
    "RV6B.3": [
        {"line_id": "RV6B.3.1", "speaker": "Rivers",
         "text": "Disband the Squad. Send them home, tonight, while the city is still quiet enough to let them go, and the Squad stops being a squad.",
         "direction": "Rivers, disbanding them. The order is a release, not a command.",
         "status": SCRIPTED},
        {"line_id": "RV6B.3.2", "speaker": "Rivers",
         "text": "Keep them on the streets. The city still needs order, and the streets stay quiet, because the Squad is on them, and you tell yourself that is order.",
         "direction": "Rivers, keeping them out. The streets stay quiet, and he does not ask why.",
         "status": SCRIPTED},
    ],
    "RV6B.5": [
        {"line_id": "RV6B.5.1", "speaker": "Rivers",
         "text": "Tell the city the truth. About the wall, and what it cost, while the broadcast is honest, for once, and the city hears it, all of it.",
         "direction": "Rivers, telling the truth. The broadcast is honest, for once.",
         "status": SCRIPTED},
        {"line_id": "RV6B.5.2", "speaker": "Rivers",
         "text": "Keep the lie. The city is not ready for the truth, and the broadcast says what it always says, and the city believes what it always believed.",
         "direction": "Rivers, keeping the lie. The broadcast is the same as always.",
         "status": SCRIPTED},
    ],
})

VO_SCRIPT.update({
    # -- Trials 2-7 (sprint 3 of 10: VO completion) --
    "T2B.10": [
        {"line_id": "CE_trial2_smoke_hall_1", "speaker": "Josh",
         "text": "Smoke is thick. I cannot see him. Listen for him, and call out if you hear anything move.",
         "direction": "Bark, in the smoke. He cannot see, so he listens.",
         "status": SCRIPTED},
    ],
    "T2B.10a": [
        {"line_id": "T2B.10a.1", "speaker": "Tyler",
         "text": "They will not believe all of it. They will believe enough, and enough is all we need, so tell them everything.",
         "direction": "Tyler, to the police. He knows what enough looks like.",
         "status": SCRIPTED},
        {"line_id": "T2B.10a.2", "speaker": "John",
         "text": "Let them wonder. The landlord will wonder more, and wondering is the closest thing to justice he will get tonight.",
         "direction": "John, walking away. The mystery is the punishment.",
         "status": SCRIPTED},
    ],
    "T2B.10b": [
        {"line_id": "T2B.10b.1", "speaker": "Arsonist",
         "text": "The landlord. He paid me at the Golden Lantern, and I am telling you because you are the first person who ever asked.",
         "direction": "Arsonist, pressed. The name comes out like a confession.",
         "status": SCRIPTED},
        {"line_id": "T2B.10b.2", "speaker": "Josh",
         "text": "He says nothing. The landlord will hire another man, and the name does not change what happens next.",
         "direction": "Narration. Silence, and a landlord who will do it again.",
         "status": SCRIPTED},
    ],
    "T2B.3a": [
        {"line_id": "T2B.3a.1", "speaker": "Tenant",
         "text": "The landlord's man. He comes when the rent is late, and he does not knock, and he does not leave until he is paid.",
         "direction": "Tenant, on the roof. She has seen him before.",
         "status": SCRIPTED},
        {"line_id": "T2B.3a.2", "speaker": "Tenant",
         "text": "Tonight? You know? She runs for the stairs, because tonight is the night, and she believes you.",
         "direction": "Tenant, running. The warning is the first good news she has had.",
         "status": SCRIPTED},
    ],
    "T3B.2a": [
        {"line_id": "T3B.2a.1", "speaker": "Waiter",
         "text": "The service corridor, eleven sharp. Every year. He goes there when the speeches end, and he does not like to be followed.",
         "direction": "Waiter, pumped. The schedule is the whole secret.",
         "status": SCRIPTED},
        {"line_id": "T3B.2a.2", "speaker": "Josh",
         "text": "You smile, take the champagne, and say nothing useful. The waiter moves on, and you will have to watch the corridor yourself.",
         "direction": "Narration. The deflection worked, and it cost him the schedule.",
         "status": SCRIPTED},
    ],
    "T3B.7a": [
        {"line_id": "T3B.7a.1", "speaker": "Assistant",
         "text": "Was it? Or was it the easy one? She does not look at you, and the question hangs there, because she already knows the answer.",
         "direction": "Assistant, sharp. Ten seconds, and she uses every one.",
         "status": SCRIPTED},
        {"line_id": "T3B.7a.2", "speaker": "Assistant",
         "text": "So does a city that trusts you. You are spending that too, and you will run out of it long before you run out of money.",
         "direction": "Assistant, cold. The mirror, held up again.",
         "status": SCRIPTED},
    ],
    "T3B.7b": [
        {"line_id": "T3B.7b.1", "speaker": "Assistant",
         "text": "The research, then. It had better be worth him, because he is the price, and you are the one paying it.",
         "direction": "Assistant, accepting the choice. The money goes to the lab.",
         "status": SCRIPTED},
        {"line_id": "T3B.7b.2", "speaker": "Assistant",
         "text": "The city, then. You are buying it, one dead man at a time, and the plaza will have your name on it.",
         "direction": "Assistant, bitter. The brass plaque is the whole of it.",
         "status": SCRIPTED},
    ],
    "T3B.9a": [
        {"line_id": "T3B.9a.1", "speaker": "Josh",
         "text": "You are a donor, and the car is a loaner. You tip him, and walk out, and he pockets the tip and forgets the plates.",
         "direction": "Narration. The tip buys a blind eye.",
         "status": SCRIPTED},
        {"line_id": "T3B.9a.2", "speaker": "Josh",
         "text": "You are lost, so you ask him the way to the plaza, and walk out the other way, while he points the wrong way for you.",
         "direction": "Narration. Lost is the best cover story he has.",
         "status": SCRIPTED},
    ],
    "T4B.2a": [
        {"line_id": "T4B.2a.1", "speaker": "Josh",
         "text": "You offer him cigarettes, because men on night rounds always take them. He takes two, and calls you a surveyor, and waves you on.",
         "direction": "Narration. Two cigarettes buy the whole site.",
         "status": SCRIPTED},
        {"line_id": "T4B.2a.2", "speaker": "Watchman",
         "text": "Then I will find another round. But not tonight. Tonight I am still here, and the extension is still standing.",
         "direction": "Watchman, walking on. The truth did not scare him.",
         "status": SCRIPTED},
    ],
    "T4B.4a": [
        {"line_id": "T4B.4a.1", "speaker": "Josh",
         "text": "You warn him. The line is condemned, and his round ends with it, so he climbs down, and says he will find another line.",
         "direction": "Narration. The warning gets him off the crane in time.",
         "status": SCRIPTED},
        {"line_id": "T4B.4a.2", "speaker": "Josh",
         "text": "You say nothing. He is a surveyor's problem, not yours, and he goes back to the crane, and he will be on it when the line is condemned.",
         "direction": "Narration. Silence, and the cost of it, stated plainly.",
         "status": SCRIPTED},
    ],
    "T5B.2a": [
        {"line_id": "T5B.2a.1", "speaker": "Judge",
         "text": "Thank you. The ruling matters more than you know, and you have just saved it, and you do not even know what it says.",
         "direction": "Judge, grateful. She does not know what she almost lost.",
         "status": SCRIPTED},
        {"line_id": "T5B.2a.2", "speaker": "Josh",
         "text": "You point her at the wrong shelf, and she thanks you, and walks to it. An hour, bought with a lie, and the ruling waits.",
         "direction": "Narration. The lie buys an hour, and an hour is enough.",
         "status": SCRIPTED},
    ],
    "T5B.5a": [
        {"line_id": "T5B.5a.1", "speaker": "Josh",
         "text": "You take the note. It is the only thing in the city that says what she meant, and it says the decree must not pass.",
         "direction": "Narration. The note, in his pocket, is the whole proof.",
         "status": SCRIPTED},
        {"line_id": "T5B.5a.2", "speaker": "Josh",
         "text": "You leave it on her desk. She will find it, and wonder who read it, and wonder what it means that someone did.",
         "direction": "Narration. The note stays, and the question stays with it.",
         "status": SCRIPTED},
    ],
    "T6B.2a": [
        {"line_id": "T6B.2a.1", "speaker": "Postman",
         "text": "Thirty years. I know every house on it, and I know every face, except yours, and that is strange.",
         "direction": "Postman, on his round. Thirty years, and one new face.",
         "status": SCRIPTED},
        {"line_id": "T6B.2a.2", "speaker": "Postman",
         "text": "Rain by noon, I reckon. You agree, because it is the safest lie in the world, and the letter is in your pocket.",
         "direction": "Postman, about the weather. The small talk hides the theft.",
         "status": SCRIPTED},
    ],
    "T6B.4b": [
        {"line_id": "T6B.4b.1", "speaker": "Neighbour",
         "text": "Oh. I made a pie. She takes it back inside, because they changed their minds, and they are not coming.",
         "direction": "Neighbour, disappointed. The pie was for people who will never arrive.",
         "status": SCRIPTED},
        {"line_id": "T6B.4b.2", "speaker": "Josh",
         "text": "You say nothing and let her wait with the pie, for people who will never arrive, and the pie gets cold on the step.",
         "direction": "Narration. The silence is the cruelest choice here.",
         "status": SCRIPTED},
    ],
    "T7B.2a": [
        {"line_id": "T7B.2a.1", "speaker": "Protester",
         "text": "Then we wait. We can wait, because waiting is what we do, and the deal is coming, even if it is not.",
         "direction": "Protester, hopeful. She will wait for a deal that no longer exists.",
         "status": SCRIPTED},
        {"line_id": "T7B.2a.2", "speaker": "Protester",
         "text": "Then we march anyway. She will march into a crackdown you made, and she does not know you made it.",
         "direction": "Protester, defiant. The truth would have stopped her, and you did not tell it.",
         "status": SCRIPTED},
    ],
    "T7B.5a": [
        {"line_id": "T7B.5a.1", "speaker": "Aide",
         "text": "You saw it too? Then it was real. She cries, because someone else saw the deal, and it was real, and it is gone.",
         "direction": "Aide, comforted. Being believed is the whole of it.",
         "status": SCRIPTED},
        {"line_id": "T7B.5a.2", "speaker": "Josh",
         "text": "You walk past. She is an aide's problem, not yours, and she cries alone, in City Hall, while you keep walking.",
         "direction": "Narration. Walking past is a choice, and it has a face.",
         "status": SCRIPTED},
    ],
    # -- Trials / anchors deepening 2 (Nov 21) -------------------------
    # One real choice per trial and per anchor, after the snap-back /
    # before the return. Full spoken lines, in character voice, no em
    # dashes, status always "scripted — no recording yet".
    "T2B.12c": [
        {"line_id": "T2B.12c.1", "speaker": "Tenant",
         "text": "Then he will pay. Good. The block will remember you asked, and the landlord will remember that someone asked.",
         "direction": "Tenant, at her window. Relief, and a little steel.",
         "status": SCRIPTED},
        {"line_id": "T2B.12c.2", "speaker": "Josh",
         "text": "She nods, and goes back inside. The block will never know his name, and the landlord will hire another man.",
         "direction": "Narration. Silence, and a name that stays unspoken.",
         "status": SCRIPTED},
    ],
    "T3B.12c": [
        {"line_id": "T3B.12c.1", "speaker": "Donor",
         "text": "To Rivers Plaza. To the man who made it, and to the city that will carry his name in brass.",
         "direction": "Donor, raising a glass. The toast is the whole room.",
         "status": SCRIPTED},
        {"line_id": "T3B.12c.2", "speaker": "Josh",
         "text": "You walk away. The toast goes on without you, and the plaza keeps your name whether you drink to it or not.",
         "direction": "Narration. Walking away from your own celebration.",
         "status": SCRIPTED},
    ],
    "T4B.7b": [
        {"line_id": "T4B.7b.1", "speaker": "Foreman",
         "text": "Paid, then. I will tell the men the line was condemned, not cursed, and they will believe me because I was paid.",
         "direction": "Foreman, counting the money. Paid is the whole argument.",
         "status": SCRIPTED},
        {"line_id": "T4B.7b.2", "speaker": "Josh",
         "text": "He watches you go. The men will hear about the surveyor who did not pay, and the story will outlive the line.",
         "direction": "Narration. Unpaid, and watched going.",
         "status": SCRIPTED},
    ],
    "T5B.7b": [
        {"line_id": "T5B.7b.1", "speaker": "Clerk",
         "text": "Then the decree is already here, and I helped file it. I filed it. I need to sit down.",
         "direction": "Clerk, realising. The truth lands all at once.",
         "status": SCRIPTED},
        {"line_id": "T5B.7b.2", "speaker": "Josh",
         "text": "She believes you. She files the blank copy and goes home, and the decree goes through because she did her job.",
         "direction": "Narration. The lie is filed, and it looks like the truth.",
         "status": SCRIPTED},
    ],
    "T6B.7b": [
        {"line_id": "T6B.7b.1", "speaker": "Neighbour",
         "text": "Then I will eat it myself, and think of them. A pie is a pie, and they were a family, wherever they are.",
         "direction": "Neighbour, with the pie. Kindness, with nowhere to put it.",
         "status": SCRIPTED},
        {"line_id": "T6B.7b.2", "speaker": "Josh",
         "text": "She waits, with the pie, for people who will never arrive. The house is sold, and the pie is still warm.",
         "direction": "Narration. Waiting, with nowhere for the waiting to go.",
         "status": SCRIPTED},
    ],
    "T7B.7b": [
        {"line_id": "T7B.7b.1", "speaker": "Aide",
         "text": "You saw it too? Then it was real. I held it, and you saw it, and that is enough to keep going.",
         "direction": "Aide, comforted again. Being believed twice is the whole of it.",
         "status": SCRIPTED},
        {"line_id": "T7B.7b.2", "speaker": "Josh",
         "text": "You walk past again. She cries alone, in City Hall, and she stops asking anyone if it was real.",
         "direction": "Narration. Walking past twice is a pattern, not an accident.",
         "status": SCRIPTED},
    ],
    "A2B.7d": [
        {"line_id": "A2B.7d.1", "speaker": "Neighbour",
         "text": "Then I will come back tomorrow, and he will be here. He is always here. He has always been here.",
         "direction": "Neighbour, certain. The shop is a fact of his life.",
         "status": SCRIPTED},
        {"line_id": "A2B.7d.2", "speaker": "Josh",
         "text": "He believes you. He buys his bread and leaves, and the shop is still standing, for now, because he believes it is.",
         "direction": "Narration. The lie is kinder than the truth, and it still does not help.",
         "status": SCRIPTED},
    ],
    "A3B.6d": [
        {"line_id": "A3B.6d.1", "speaker": "Neighbour",
         "text": "Inside? It is a quiet street. Nothing ever happens here. Nothing ever happens on this street.",
         "direction": "Neighbour, at the fence. Certain, because the street has always been quiet.",
         "status": SCRIPTED},
        {"line_id": "A3B.6d.2", "speaker": "Josh",
         "text": "She goes back inside. The night goes on exactly as it always did, because it never could have gone another way.",
         "direction": "Narration. Silence, and a night that does not change.",
         "status": SCRIPTED},
    ],
    "A4B.7d": [
        {"line_id": "A4B.7d.1", "speaker": "Josh",
         "text": "He nods, like that explains it. It does not. He goes back inside, and his father's name is on the page, in your bag.",
         "direction": "Narration. The name is told, and the boy is still ten, and that is the whole of it.",
         "status": SCRIPTED},
        {"line_id": "A4B.7d.2", "speaker": "Josh",
         "text": "He goes back inside, and the name stays on the page, in your bag. The boy keeps the father he remembers.",
         "direction": "Narration. The name is kept, and the boy is kept, and neither is the same as the other.",
         "status": SCRIPTED},
    ],
})

# Trials / anchors deepening 3 (Nov 21): one scripted entry per new
# choice beat. Line 1 is the speaker the choice addresses; line 2
# is Josh / narration, the Sight close that reads the flag.
VO_SCRIPT.update({
    "T2B.12e": [
        {"line_id": "T2B.12e.1", "speaker": "Mother",
         "text": "Then I owe a stranger my son, and I will owe him for the rest of my life. Tell him I said thank you, and tell him the block knows his name.",
         "direction": "Mother, on the corner. Gratitude, and a debt she cannot repay.",
         "status": SCRIPTED},
        {"line_id": "T2B.12e.2", "speaker": "Josh",
         "text": "She goes back to the corner, watching her son, and never learns the stranger's name, and the block stays alive without knowing who saved it.",
         "direction": "Narration. Silence, and a rescue that stays anonymous.",
         "status": SCRIPTED},
    ],
    "T3B.12e": [
        {"line_id": "T3B.12e.1", "speaker": "Daughter",
         "text": "Then the name in brass is a price, not a prize, and I will remember that every time I walk across this plaza.",
         "direction": "Daughter, with her father's champagne. The toast turns serious.",
         "status": SCRIPTED},
        {"line_id": "T3B.12e.2", "speaker": "Josh",
         "text": "She nods, and drinks to the plaza, and never asks what it cost again, and the brass keeps the name whether she asks or not.",
         "direction": "Narration. Deflection, and a toast that goes on anyway.",
         "status": SCRIPTED},
    ],
    "T4B.7d": [
        {"line_id": "T4B.7d.1", "speaker": "Operator",
         "text": "Then I will find another line, and another crane, because a man needs a line to work, and this one is condemned for good.",
         "direction": "Operator, back on the site. Resigned, and already looking for the next line.",
         "status": SCRIPTED},
        {"line_id": "T4B.7d.2", "speaker": "Josh",
         "text": "He watches the empty sky, and waits for a train that will never come, and the cranes stand still, and nobody tells him why.",
         "direction": "Narration. Silence, and a man waiting on an empty site.",
         "status": SCRIPTED},
    ],
    "T5B.7d": [
        {"line_id": "T5B.7d.1", "speaker": "Judge",
         "text": "Then the law is a forgery, and I am its clerk, and I will write an injunction, because someone has to stop a decree that was made, not passed.",
         "direction": "Judge, back in the archive. The truth lands, and she reaches for her pen.",
         "status": SCRIPTED},
        {"line_id": "T5B.7d.2", "speaker": "Josh",
         "text": "She believes you, and goes back to her desk, and the decree goes through as if it were law, because she did her job and never knew.",
         "direction": "Narration. The lie is filed, and it looks like the truth.",
         "status": SCRIPTED},
    ],
    "T6B.7d": [
        {"line_id": "T6B.7d.1", "speaker": "Boy",
         "text": "Almost? Then where did they go, and did they not want the house, and can I have their room if they never come back?",
         "direction": "Boy, playing in the yard. A child's questions, one after another.",
         "status": SCRIPTED},
        {"line_id": "T6B.7d.2", "speaker": "Josh",
         "text": "He keeps playing, and the house stays a stranger's house, and the porch light comes on for him, and he never hears its story.",
         "direction": "Narration. Silence, and a yard whose story stays untold.",
         "status": SCRIPTED},
    ],
    "T7B.7d": [
        {"line_id": "T7B.7d.1", "speaker": "Mayor",
         "text": "Burned? Then I had nothing to offer, and the Guard did the rest, and the city locked down because a paper was missing.",
         "direction": "Mayor, back in his office. A man realising his deal was never his.",
         "status": SCRIPTED},
        {"line_id": "T7B.7d.2", "speaker": "Josh",
         "text": "He searches his desk, and the podium stays empty, and the city locks down without him, and nobody tells him why.",
         "direction": "Narration. Silence, and a mayor looking for a paper that is gone.",
         "status": SCRIPTED},
    ],
    "A2B.7f": [
        {"line_id": "A2B.7f.1", "speaker": "Regular",
         "text": "Then I will keep the bread, and come back tomorrow anyway, because he is always here, and he has always been here.",
         "direction": "Regular, back at the counter. Certain, because the shop is a fact of his life.",
         "status": SCRIPTED},
        {"line_id": "A2B.7f.2", "speaker": "Josh",
         "text": "He believes you, buys his bread, and leaves, and the shop is still standing, for now, because he believes it is.",
         "direction": "Narration. The lie is kinder than the truth, and it still does not help.",
         "status": SCRIPTED},
    ],
    "A3B.6f": [
        {"line_id": "A3B.6f.1", "speaker": "Neighbour",
         "text": "Inside? It is a quiet street, and nothing ever happens here, and nothing ever happens on this street, ever.",
         "direction": "Neighbour, at the fence. Certain, because the street has always been quiet.",
         "status": SCRIPTED},
        {"line_id": "A3B.6f.2", "speaker": "Josh",
         "text": "She goes back inside, and the light stays on, and the night goes on exactly as it always did, because it never could have gone another way.",
         "direction": "Narration. Silence, and a night that does not change.",
         "status": SCRIPTED},
    ],
    "A4B.7f": [
        {"line_id": "A4B.7f.1", "speaker": "Landlady",
         "text": "Then the names are what they wanted, and they always want the names, and the paper is the only thing they ever take.",
         "direction": "Landlady, broom in hand. She has seen men in black before.",
         "status": SCRIPTED},
        {"line_id": "A4B.7f.2", "speaker": "Josh",
         "text": "She sweeps the hallway, and the boy goes back inside, and the name stays on the page, in your bag, where she will never read it.",
         "direction": "Narration. Silence, and a hallway that remembers anyway.",
         "status": SCRIPTED},
    ],
})

def _response_speaker(beat_id, line_id, response):
    """The speaker the registry response names, or None. Responses are
    'Name: \"line\"' or narration ('You step in...'). 'The donor' /
    'The leader' style prefixes map to their cast names; 'Detective
    Okafor' maps to 'Okafor'."""
    _MAP = {"leader": "Squad Leader", "donor": "Donor", "clerk": "Clerk",
            "mother": "Mother", "daughter": "Daughter", "operator": "Operator",
            "boy": "Boy", "mayor": "Mayor", "regular": "Regular",
            "landlady": "Landlady",
            "foreman": "Foreman", "driver": "Driver", "aide": "Aide",
            "assistant": "Assistant", "officer": "Officer",
            "medic": "Squad Medic", "arsonist": "Arsonist",
            "tenant": "Tenant", "waiter": "Waiter",
            "watchman": "Watchman", "judge": "Judge",
            "postman": "Postman", "neighbour": "Neighbour",
            "protester": "Protester"}
    # A "(Flag: ...)" suffix is metadata, not dialogue: strip it before
    # parsing, or "Dylan exhales. ... (Flag: sided_dylan_ch9)" misreads
    # as Dylan speaking.
    response = response.split(" (Flag:", 1)[0]
    if ":" not in response:
        return None
    head = response.split(":", 1)[0].strip()
    if not head:
        return None
    # "Ava would have said: ..." — the first word names the speaker.
    # "Witmore, quiet: ..." carries a comma; strip it first.
    first = head.split()[0].rstrip(",")
    if first in VO_SPEAKERS:
        return first
    if head.lower() in ("f.a.r. leader", "far leader"):
        return "FAR Leader"
    if head == "FAR":
        return "FAR Commander"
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


# -- Josh deepening 2 (Sprint 8 of 10) --------------------------------
# One real choice per new Josh dialogue beat. Full spoken lines, in
# character voice, no em dashes, status always "scripted — no
# recording yet".
VO_SCRIPT.update({
    "J08.5a": [
        {"line_id": "J08.5a.1", "speaker": "Squad Leader",
         "text": "Then we carry it. Together, or not at all. That is what a unit is for, and you are one of us now.",
         "direction": "Squad Leader, quiet. He has already decided to carry it too.",
         "status": SCRIPTED},
        {"line_id": "J08.5a.2", "speaker": "Squad Leader",
         "text": "Good. Stay cold. That is the job, and the only way anyone here gets home tonight.",
         "direction": "Squad Leader, flat, approving. He has already moved on.",
         "status": SCRIPTED},
    ],
    "J11.2b": [
        {"line_id": "J11.2b.1", "speaker": "Ava",
         "text": "Good. Now it is a plan, not a guess. My marks, my building, and we are going in together.",
         "direction": "Ava, pencil in hand. Certain, and a little proud of it.",
         "status": SCRIPTED},
        {"line_id": "J11.2b.2", "speaker": "Ava",
         "text": "Fine. But my mark was better, and when it matters, you will wish you had let me hold the pencil.",
         "direction": "Ava, teasing, not angry. She lets him have the pencil.",
         "status": SCRIPTED},
    ],
    "J11.3a": [
        {"line_id": "J11.3a.1", "speaker": "Dylan",
         "text": "She never loses anything. That is why it is hers, and that is why the march trusts her with the names.",
         "direction": "Dylan, matter of fact. Ava is the safe pair of hands.",
         "status": SCRIPTED},
        {"line_id": "J11.3a.2", "speaker": "Dylan",
         "text": "He will keep it safe. Jokes are how he carries things, and he has never dropped one yet.",
         "direction": "Dylan, half smiling. Charlie is chaos, but reliable chaos.",
         "status": SCRIPTED},
    ],
    "J11.3b": [
        {"line_id": "J11.3b.1", "speaker": "Charlie",
         "text": "Fine. But when it floods, I get to say I told you so, and I will say it in writing, so nobody forgets.",
         "direction": "Charlie, mock wounded. He will say it, and they know it.",
         "status": SCRIPTED},
        {"line_id": "J11.3b.2", "speaker": "Charlie",
         "text": "Yes! Roofs. I knew you would come around. The sewers flood, the roofs do not, and I am a genius.",
         "direction": "Charlie, triumphant. The roof route is his, and he knows it.",
         "status": SCRIPTED},
    ],
    "J13.1b": [
        {"line_id": "J13.1b.1", "speaker": "Dylan",
         "text": "His name is Marek. Remember it. The memorial will need it, and now it has it, because you asked.",
         "direction": "Dylan, kneeling. A name is the whole of it.",
         "status": SCRIPTED},
        {"line_id": "J13.1b.2", "speaker": "Dylan",
         "text": "He nods. Somebody will remember anyway. That is what we are for, and that is why we are here.",
         "direction": "Dylan, quiet. The remembering is the job now.",
         "status": SCRIPTED},
    ],
    "J13.2a": [
        {"line_id": "J13.2a.1", "speaker": "Dylan",
         "text": "Good. Scared is honest. Now we go, and we go together, and that is the whole plan, Josh.",
         "direction": "Dylan, in the smoke. Honest, and steady.",
         "status": SCRIPTED},
        {"line_id": "J13.2a.2", "speaker": "Dylan",
         "text": "After. He holds onto that word like a rope, and the smoke, and the plan, and the hatch ahead.",
         "direction": "Dylan, holding the word. After is the promise.",
         "status": SCRIPTED},
    ],
    "J13.3b": [
        {"line_id": "J13.3b.1", "speaker": "FAR Leader",
         "text": "Josh. Good. A name is a start, and a start is all this plan has ever needed.",
         "direction": "FAR Leader, the knife going away. A name is trust, of a kind.",
         "status": SCRIPTED},
        {"line_id": "J13.3b.2", "speaker": "FAR Leader",
         "text": "Fair. Names are earned here. Keep yours until you have earned mine, and I will keep mine until then.",
         "direction": "FAR Leader, respecting it. Names are earned, and he means it.",
         "status": SCRIPTED},
    ],
    "J16.1b": [
        {"line_id": "J16.1b.1", "speaker": "Charlie",
         "text": "She says she loves you. Every time. She says it every time, and I keep it safe, because it matters.",
         "direction": "Charlie, quiet, holding the comms. The joke is gone, for once.",
         "status": SCRIPTED},
        {"line_id": "J16.1b.2", "speaker": "Charlie",
         "text": "He stops the playback. The hall is quiet, and that is the answer, and it is enough.",
         "direction": "Charlie, stopping it gently. Once was enough.",
         "status": SCRIPTED},
    ],
    "J16.2a": [
        {"line_id": "J16.2a.1", "speaker": "Charlie",
         "text": "See? Even the elevator cannot stop us now. The music is terrible, and we are still here, and that is the point.",
         "direction": "Charlie, humming between waves. The joke is the brave part.",
         "status": SCRIPTED},
        {"line_id": "J16.2a.2", "speaker": "Charlie",
         "text": "He keeps humming, quietly, for both of you. The waves pass, the car holds, and the song holds too.",
         "direction": "Charlie, humming low. Quiet, and steady, for both of them.",
         "status": SCRIPTED},
    ],
    "J17.1b": [
        {"line_id": "J17.1b.1", "speaker": "Rivers",
         "text": "Thank you. I did not expect that, and I needed it, and I will carry it with me, whatever comes next.",
         "direction": "Rivers, breaking, grateful. The apology landed.",
         "status": SCRIPTED},
        {"line_id": "J17.1b.2", "speaker": "Rivers",
         "text": "No. It does not. I know. Sorry does not bring anyone back, and I have known that for ten years.",
         "direction": "Rivers, accepting it. The refusal is honest, and he takes it.",
         "status": SCRIPTED},
    ],
})


# -- Josh deepening 3 (Sprint 6 of the second 10) ---------------------
# One real choice per new Josh dialogue beat. Full spoken lines, in
# character voice, no em dashes, status always "scripted — no
# recording yet". The three new lens flags (guide_promised_medicine,
# told_marcher_plan, dylan_doubt_answered) sit on the second option of
# their beats, so neither the full-campaign walk nor the slice-3 cold
# walk changes its ending.
VO_SCRIPT.update({
    "J07.3a": [
        {"line_id": "J07.3a.1", "speaker": "Neighbour",
         "text": "Alright, honey. You get some sleep too. This street has seen stranger nights than this one, and we are all still here.",
         "direction": "Neighbour, unconvinced but kind. She goes back inside.",
         "status": SCRIPTED},
        {"line_id": "J07.3a.2", "speaker": "Neighbour",
         "text": "Changed? The world changes every day, honey. You just noticed it tonight. Go home and sleep it off.",
         "direction": "Neighbour, staring at the billboard, then back at him.",
         "status": SCRIPTED},
    ],
    "J9B.2a": [
        {"line_id": "J9B.2a.1", "speaker": "Sewer Guide",
         "text": "Passage. I will hold you to that word, kid. Out of this city, and nobody asks how I got there.",
         "direction": "Sewer Guide, studying him. The price is agreed, and he means it.",
         "status": SCRIPTED},
        {"line_id": "J9B.2a.2", "speaker": "Sewer Guide",
         "text": "Medicine. Not promises, not words. You are the first person down here to offer something real.",
         "direction": "Sewer Guide, shoulders dropping. The first real offer he has heard.",
         "status": SCRIPTED},
    ],
    "J12.3a": [
        {"line_id": "J12.3a.1", "speaker": "FAR Leader",
         "text": "Then the war just changed shape, and we had better be ready for it. Keep that rig close, Josh.",
         "direction": "FAR Leader, very still. The secret is big, and she knows it.",
         "status": SCRIPTED},
        {"line_id": "J12.3a.2", "speaker": "FAR Leader",
         "text": "Secrets keep, kid. For now. But a secret this big will want telling, sooner or later.",
         "direction": "FAR Leader, watching him, then letting it go. For now.",
         "status": SCRIPTED},
    ],
    "J13B.1b": [
        {"line_id": "J13B.1b.1", "speaker": "Charlie",
         "text": "See? I told you. My wires never fail. Except that once, and we do not talk about that once.",
         "direction": "Charlie, grinning. His wires hold, and he knows it.",
         "status": SCRIPTED},
        {"line_id": "J13B.1b.2", "speaker": "Charlie",
         "text": "Fine. Her way, then. But when it works, remember who wired it first. That would be me.",
         "direction": "Charlie, mock wounded. Ava rewired it, and he will not forget.",
         "status": SCRIPTED},
    ],
    "J14.1a": [
        {"line_id": "J14.1a.1", "speaker": "Marcher",
         "text": "We will hold it. Go. The crowd is yours up here, and the lab is yours down there.",
         "direction": "Marcher, turning back to the crowd. She holds the line.",
         "status": SCRIPTED},
        {"line_id": "J14.1a.2", "speaker": "Marcher",
         "text": "Then go. We will carry it up here, and you carry it under. That is the whole plan now.",
         "direction": "Marcher, quiet, then squeezing his arm. She carries the plan now.",
         "status": SCRIPTED},
    ],
    "J15.2a": [
        {"line_id": "J15.2a.1", "speaker": "Ava",
         "text": "East it is. Walk when I say walk, stop when I say stop. Two guards, and I am watching both.",
         "direction": "Ava, on comms. Calm, counting, watching both guards.",
         "status": SCRIPTED},
        {"line_id": "J15.2a.2", "speaker": "Ava",
         "text": "West it is. One camera, and I own it. Walk like you belong here, because tonight you do.",
         "direction": "Ava, on comms. One camera, and she owns it.",
         "status": SCRIPTED},
    ],
    "J16.3a": [
        {"line_id": "J16.3a.1", "speaker": "Charlie",
         "text": "You are on. And I am buying nothing, because I am winning, and the lab is only one floor up.",
         "direction": "Charlie, out of breath, laughing. The race is on.",
         "status": SCRIPTED},
        {"line_id": "J16.3a.2", "speaker": "Charlie",
         "text": "Okay. Breathing. Saving it. The laugh waits for later, and later is coming, I promise.",
         "direction": "Charlie, nodding, breathing hard. The laugh waits for later.",
         "status": SCRIPTED},
    ],
    "J17.3a": [
        {"line_id": "J17.3a.1", "speaker": "Charlie",
         "text": "Okay. Okay. Let us go. I was never scared, I was just taking a moment. A long moment.",
         "direction": "Charlie, at the edge of the portal. He steps forward on his own.",
         "status": SCRIPTED},
        {"line_id": "J17.3a.2", "speaker": "Charlie",
         "text": "You pushed me! Alright, alright, I am through. You owe me a push back, on the other side.",
         "direction": "Charlie, yelping, then laughing on the other side of the portal.",
         "status": SCRIPTED},
    ],
    "J18.3a": [
        {"line_id": "J18.3a.1", "speaker": "Cashier",
         "text": "I told him three boys bought clothes. That is all I know, and that is all I am telling anyone.",
         "direction": "Cashier, after a long look. She has already said all she will say.",
         "status": SCRIPTED},
        {"line_id": "J18.3a.2", "speaker": "Cashier",
         "text": "Go on, then. I have a shop to run, and I have already seen enough for one day.",
         "direction": "Cashier, watching him go. Her shop, her quiet.",
         "status": SCRIPTED},
    ],
    "J19.2a": [
        {"line_id": "J19.2a.1", "speaker": "Dylan",
         "text": "Right. We decide in the library. The doubt can walk with me, but it does not get a vote.",
         "direction": "Dylan, unsatisfied, following him down the hall. The doubt walks too.",
         "status": SCRIPTED},
        {"line_id": "J19.2a.2", "speaker": "Dylan",
         "text": "Right. We are not them. We never were. That is the whole point, and I needed to hear it.",
         "direction": "Dylan, exhaling. The doubt leaves him, and he goes into the library.",
         "status": SCRIPTED},
    ],
})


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
    for bid in sorted(lines):
        if bid not in VO_SCRIPT:
            errors.append("VO script does not cover dialogue beat %s" % bid)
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
