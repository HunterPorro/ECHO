# Chapter 1 "The Ride Home": build plan

What the playable blockout in `L_Ch1_LakeHouse` covers, and where it goes past the script.
Script pages are from the Dr. Rivers screenplay; anything marked *(new)* is a design addition
for play and is open to change.

## Beats

| Beat | Script | In the level |
|---|---|---|
| C00 The Ride Home | p. 3, she takes a limo home alone | `LS_Ch1_Ride` (36 s) plays before you take control: the limo along Lakeshore Drive by the seawall, the Lakemont skyline across the water, past the neighbours' houses, the turn in, the stop at the door. *(new: the driver's lines, and Rivers' text: "3 million orders. Wish you were here." She types "proud of you" and doesn't send it.)* |
| C01 Home | p. 3, the limo pulls up to the house | Isabella steps out of the limo on the drive and walks up to the front door. `LS_Ch1_Arrival` is a separate establishing render of the house. |
| C02 Medicine | p. 3, she's sick | Hold in the kitchen to take her pills. A lore note on the counter: she missed this morning's dose. *(new: the pills as an objective)* |
| C03 Glass | p. 4, glass shatters | The patio glass breaks on a lightning strike; two robbers walk in with torches. Hide. |
| C04 Don't Breathe | p. 4, she hides | Stay hidden for a set time while they search the kitchen and great room. |
| C05 Along the Wall | p. 4, she moves along the wall | Reach the foyer without being seen. Lightning lights the house up. |
| C06 The Heel | p. 4, she fights back with her heel | Robber 2 grabs her from the coat closet; hold to fight back. |
| C07 She Saw Us | p. 4, "She saw us. KILL HER." | Run for the door. A scripted loss: fade, one shot, the chapter card. |
| C08 Eleven O'Clock | p. 4, Rivers comes home at 11 PM and finds her | Chapter 2's opening, in the same house: you're Rivers at the limo door, the front door open, her shoe beside it. Entering the foyer fades to black; the lines never show her. Ends on the "CHAPTER 2 - RAIN" card. *(new: the shoe, the wording)* |

## Additions *(new)*

- **The house.** A glass-walled modern house on Lakeshore Heights: foyer, open kitchen and great room,
  pantry, coat closet, study, hall and bedroom, a terrace on the lake. The layout is invented.
- **The storm.** Lightning every few seconds, thunder after it. It lights the house and helps the robbers see.
- **Hiding places.** The pantry, behind the kitchen island, behind the sofa, the coat closet.
- **Sight rules.** A robber sees inside his torch cone, in his own room or one open to it. Suspicion fills
  faster up close; full suspicion restarts the beat.
- **Lore.** The gala invitation on the foyer console, with "proud of you" written on the back.

## Still to do

- A true passenger mode for the ride (look around from the back seat while it drives); today it's a cinematic.
- A real car for the limo, and rain on the glass.
- MetaHumans for Isabella and the robbers, and animation for the grab, the heel and the fall.
- AI navigation for the robbers (they walk fixed patrols now).
- Port the director from editor Python to a GameMode for a packaged build.
