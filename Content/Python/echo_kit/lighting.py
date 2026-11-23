"""Lighting — the apply pass for the intro + hub LIGHTS data.

LIGHTS were data-only in v0.1 (intro_levels.LIGHTS, hub_levels.LIGHTS):
"the laptop pass applies them with trial1.light()". This module IS that
pass, as real code instead of a note:

    light_plan(map_name, lights)   pure: every entry -> a spawn spec
                                   (label, loc, kelvin, cd, radius, kind,
                                   target) with kind inferred from the label
    apply_lights(w, map_name, lights)
                                   editor: spawns the Point/Spot/Directional
                                   actors, tags them ECHO.Light.<map>.<label>
                                   so a later pass can find and retune them
    beat_light_plan(map_name, beat_id, lights)
                                   pure: per-beat intensity multipliers
                                   (e.g. the board is the brightest thing
                                   in the garage during R03)
    apply_beat(w, map_name, beat_id, lights)
                                   editor: retunes the spawned lights for a
                                   beat (base cd x multiplier), called by
                                   the directors on _start_beat

Kind inference (the LIGHTS tuples carry no kind): "Overcast" and the hub
"StreetMoon" are the sky — DirectionalLight, high up, aimed down.
"PortalCore" and "WallFlood" are aimed — SpotLight, target straight down
(portal) or across the wall (flood). Everything else is a practical —
PointLight. The builders call apply_lights() at the end of build_map(),
so a rebuilt level gets its lights; apply_beat() is the runtime half.

Nothing here touches the gala or Trial 1 lights (gala.py / trial1.py own
theirs). T1_LOOK is untouched — this pass does not change Trial 1's look.
"""
try:
    import unreal
except ImportError:  # offline / validator
    unreal = None

# util is imported lazily inside the editor-only functions below: it
# imports `unreal` at module level, so a top-level import here would
# make this module unimportable offline (the validator imports it).

# Directional (sky) lights, by label. Everything aimed is a spot, the
# rest are point practicals.
DIRECTIONAL_LABELS = {"Overcast", "StreetMoon", "BridgeMoon", "MiamiSun",
                      "CourtyardSun", "SiteSun", "PiazzaSun", "AlleyMoon", "SteppeMoon",
                      "LibrarySun", "WorkshopSun", "StudySun", "ShedSun", "CollegeSun",
                      "TerraceMoon", "MainzSun", "RomeSun", "ScutariMoon",
                      "MontgomerySun", "LangleySun", "PragueSun", "LymeMoon",
                      "DowneSun", "CambridgeSun1687", "CombaheeMoon",
                      "FromborkSun", "BrnoSun", "ParisSun", "GombeSun", "SilverSpringSun",
                      "AlexandriaSun300", "CrotonSun", "LondonSun1928", "PittsburghSun", "LondonSun1953",
                      "BostonSun1876", "MenloParkSun", "KittyHawkSun", "HarbourGraceSun", "MoonSun",
                      "NewYorkSun1888", "LondonSun1837", "PhiladelphiaSun1952", "ParisSun1829", "CanaveralSun1983"}
SPOT_LABELS = {"PortalCore", "WallFlood"}

# Beat -> {light label: intensity multiplier}. Only beats that change
# the light are listed; anything unlisted keeps its base intensity.
# Intro beats are in intro_beats.py, quest beats in quest_beats.py.
BEAT_LIGHTS = {
    # Intro: the garage board is the brightest thing in the room (R03),
    # the whiteboard glows in the dark garage (T01/T02), the portal
    # fills the lab (S01) and dims when the assistant is caged (S02),
    # the robbers' torches are the only light in the house (I03),
    # the TV is the light on shaking hands (A03).
    "R03": {"GarageWorkLamp": 1.6, "HallLamp": 0.4},
    "T01": {"GarageWorkLamp": 1.8, "HallLamp": 0.3},
    "T02": {"GarageWorkLamp": 1.8, "HallLamp": 0.3},
    "T03": {"HarvardLamp": 1.4},
    "S01": {"PortalCore": 1.5, "LabHaze": 1.2, "ControlRoom": 0.8},
    "S02": {"PortalCore": 0.8, "ControlRoom": 0.6},
    "S04": {"PortalCore": 2.0, "LabHaze": 1.5},
    "I03": {"LivingWindow": 0.5, "HallLamp": 0.3},
    "A03": {"TVGlow": 1.5, "StreetLamp": 0.5},
    "R02": {"Overcast": 1.0, "ChapelGlow": 1.3},
    # Hub: the jammer dies, so the wall flood drops (Q_FAR_RADIO.B2);
    # the ghost lab glows when the seam opens (Q_LAB_GHOST.B1).
    "Q_FAR_RADIO.B2": {"WallFlood": 0.5},
    "Q_FAR_RADIO.B3": {"WallFlood": 0.3},
    "Q_LAB_GHOST.B1": {"GhostLabGlow": 1.6},
    "Q_LAB_GHOST.B3": {"GhostLabGlow": 2.0},
    # Josh arc: the school flickers in ch. 7, the lab glows in ch. 17,
    # the portal ramps on the jump (J17.4), Miami is golden hour (J18/19).
    "J07.1": {"SchoolFlicker": 1.5, "BodegaNeon": 0.6},
    "J07.5": {"SchoolFlicker": 2.0, "BillboardGlow": 1.5},
    # Death Squad interludes (ch. 8): the flat is gaslight-dark for the
    # Khan flash (J08.4), the porch lamp is the only light when Rivers
    # waits (J08.6) and comes on when Isabella lives (J08.8).
    "J08.4": {"ChicagoFlatLamp": 0.4, "StreetMoon": 0.8},
    "J08.6": {"HousePorchLamp": 0.4, "StreetMoon": 1.2},
    "J08.7": {"HousePorchLamp": 0.6, "StreetMoon": 1.0},
    "J08.8": {"HousePorchLamp": 1.6},
    # Code Red Convoy (ch. 10): headlights on the ram (J10.2), the
    # helicopter spot on the defib (J10.5, blurry first-person) and the
    # gates (J10.7), sparks on the girder (J11B.5-6) and the collapse (J11B.7).
    "J10.2": {"ConvoyHeadlights": 1.5, "HelicopterSpot": 0.6},
    "J10.5": {"HelicopterSpot": 1.8, "ConvoyHeadlights": 0.5},
    "J10.7": {"HelicopterSpot": 1.6},
    "J11B.5": {"TrainSparks": 1.6},
    "J11B.6": {"GirderWorkLamp": 1.5, "TrainSparks": 1.2},
    "J11B.7": {"TrainSparks": 0.3, "GirderWorkLamp": 0.5},
    "J15.3": {"GuardRoomLamp": 1.4},
    "J16.1": {"SpiderLaser": 1.8, "LabGlow": 0.4},
    "J16.2": {"ElevatorGlow": 1.6},
    # Josh deepening 2 (Sprint 8 of 10): the flat lamp stays low for
    # the second debrief (J08.5a) and the school flickers for the
    # other-timeline sight (J08.9a); the planning lamp carries the
    # map beats (J11.2b/3a/3b); the warehouse lamp carries the ch. 13
    # talks (J13.1b/2a/3b); the spider laser and elevator glow carry
    # the ch. 16 beats (J16.1b/2a); the portal and lab glow carry the
    # apology and the lab after (J17.1b/2a).
    "J08.5a": {"ChicagoFlatLamp": 1.2, "StreetMoon": 0.8},
    "J08.9a": {"SchoolFlicker": 1.6, "StreetMoon": 0.8},
    "J11.2b": {"PlanningLamp": 1.4, "SewerLamp": 0.8},
    "J11.3a": {"PlanningLamp": 1.2, "ManholeLight": 0.8},
    "J11.3b": {"PlanningLamp": 1.2, "SewerLamp": 0.9},
    "J13.1b": {"WarehouseLamp": 1.4},
    "J13.2a": {"WarehouseLamp": 1.2, "BridgeMoon": 0.8},
    "J13.3b": {"WarehouseLamp": 1.6},
    "J16.1b": {"SpiderLaser": 1.2, "LabGlow": 0.6},
    "J16.2a": {"ElevatorGlow": 1.4},
    "J17.1b": {"PortalCore": 1.4, "LabGlow": 1.2},
    "J17.2a": {"LabGlow": 1.6, "PortalCore": 0.8},
    # Josh deepening 3 (Sprint 6 of the second 10): the street moon
    # carries the neighbour and the guide's price (J07.3a / J9B.2a);
    # the helicopter spot carries the gates (J10.7a); the warehouse
    # lamp carries the warehouse after and the crossed wires
    # (J12.3a / J13B.1b); the porch lamp carries the porch light
    # (J13C.1a); the sewer lamp carries the crowd (J14.1a); the guard
    # room lamp carries Ava's count (J15.2a); the lab glow carries the
    # stairwell (J16.3a); the portal and lab glow carry Charlie's
    # hesitation (J17.3a); the store neon carries the cashier
    # (J18.3a); the library lamp carries Dylan's doubt (J19.2a).
    "J07.3a": {"StreetMoon": 1.2, "SchoolFlicker": 0.8},
    "J9B.2a": {"StreetMoon": 1.0},
    "J10.7a": {"HelicopterSpot": 1.6, "ConvoyHeadlights": 0.8},
    "J12.3a": {"WarehouseLamp": 1.4},
    "J13B.1b": {"WarehouseLamp": 1.2},
    "J13C.1a": {"HousePorchLamp": 1.2, "StreetMoon": 0.8},
    "J14.1a": {"SewerLamp": 1.2},
    "J15.2a": {"GuardRoomLamp": 1.4},
    "J16.3a": {"LabGlow": 1.2},
    "J17.3a": {"PortalCore": 1.6, "LabGlow": 1.0},
    "J18.3a": {"StoreNeon": 1.2, "MiamiSun": 0.8},
    "J19.2a": {"LibraryLamp": 1.2, "MiamiSun": 0.6},
    "J17.1": {"PortalCore": 1.5, "LabGlow": 1.2},
    "J17.4": {"PortalCore": 2.0, "LabGlow": 1.5},
    "J18.1": {"MiamiSun": 1.2, "StoreNeon": 1.0},
    "J19.4": {"LibraryLamp": 0.5, "MiamiSun": 0.6},
    # Rivers interludes: the wall map is the brightest thing in the
    # office (RV1B.2 / RV2B.5), the boardroom lamp carries the
    # briefing and the broadcast (RV1B.5 / RV2B.4), the terrace moon
    # watches the protest (RV2B.3), the porch lamp is the only light
    # when the shot is heard (RV3B.6), the portal fills the lab one
    # last time (RV4B.2 / RV4B.5).
    "RV1B.2": {"OfficeLamp": 1.4},
    "RV1B.5": {"BoardLamp": 1.6},
    "RV2B.2": {"OfficeLamp": 1.5},
    "RV2B.3": {"TerraceMoon": 1.3},
    "RV2B.4": {"BoardLamp": 1.4},
    "RV2B.5": {"OfficeLamp": 1.4},
    "RV3B.3": {"StreetMoon": 1.2, "HouseLamp": 0.6},
    "RV3B.6": {"HouseLamp": 0.5, "StreetMoon": 1.1},
    "RV4B.2": {"PortalCore": 1.2, "LabHaze": 0.8},
    "RV4B.5": {"ControlRoom": 1.3, "PortalCore": 0.8},
    # RV5 (the crackdown, S4 office): the wall map again (RV5B.2), the
    # boardroom lamp carries the second broadcast (RV5B.5), the ruling
    # on the wall (RV5B.6) is lit like the ruling itself (RV2B.2).
    "RV5B.2": {"OfficeLamp": 1.4},
    "RV5B.5": {"BoardLamp": 1.5},
    "RV5B.6": {"OfficeLamp": 1.3},
    # RV6 (the last order, S4 office): the wall map one more time
    # (RV6B.2), the boardroom lamp carries the last broadcast
    # (RV6B.5), the crackdown order on the wall (RV6B.6) is lit like
    # the ruling itself (RV2B.2 / RV5B.6).
    "RV6B.2": {"OfficeLamp": 1.4},
    "RV6B.5": {"BoardLamp": 1.5},
    "RV6B.6": {"OfficeLamp": 1.3},
    "RV6B.2": {"OfficeLamp": 1.4},
    "RV6B.5": {"BoardLamp": 1.5},
    "RV6B.6": {"OfficeLamp": 1.3},
    # RV7 (the ledger, S4 office): the wall map one last time
    # (RV7B.2), the window holds the last look at the city
    # (RV7B.5), the Squad on the wall (RV7B.6) is lit like the
    # ruling itself (RV2B.2 / RV5B.6 / RV6B.6).
    "RV7B.2": {"OfficeLamp": 1.4},
    "RV7B.5": {"OfficeLamp": 1.4},
    "RV7B.6": {"OfficeLamp": 1.3},
    # Trials 2-7: the fire glows in the tenement (T2B.6), the hall dims
    # for the fundraiser (T3B.4), the site floods go dark on the swap
    # (T4B.5), the archive lamp is the only light (T5B.4), the street
    # lamp flickers on the family edit (T6B.4), City Hall goes dark on
    # the burn (T7B.5).
    "T2B.6": {"FireGlow": 1.8, "TenementLamp": 0.5},
    "T2B.12": {"FireGlow": 0.3, "SavedBlockLamp": 1.2},
    "T3B.4": {"HallChandelier": 0.6, "StreetLamp1990s": 1.2},
    "T3B.12": {"PlazaGlow": 1.5, "HallChandelier": 0.8},
    "T4B.5": {"SiteFlood": 0.3, "OfficeLamp": 1.4},
    "T4B.7": {"TrackMoon": 1.2, "SiteFlood": 0.5},
    "T5B.4": {"ArchiveLamp": 1.6, "CourthouseLamp": 0.4},
    "T5B.7": {"ChambersLamp": 0.5, "ArchiveLamp": 0.8},
    "T6B.4": {"StreetLamp": 0.6, "PostOfficeLamp": 1.4},
    "T6B.7": {"HouseLamp": 1.2, "StreetLamp": 0.8},
    "T7B.5": {"CityHallLamp": 0.3, "PlazaLamp": 1.5},
    "T7B.7": {"GarageLamp": 0.6, "CityHallLamp": 0.8},
    # Trials deepening (Nov 21): +3 beats per trial. Every entry reuses
    # a light that already exists on that trial's map (trials_levels
    # LIGHTS) — no new light actors, so the mock actor counts do not move.
    "T2B.6b": {"FireGlow": 1.2, "TenementLamp": 0.5},
    "T2B.10b": {"FireGlow": 0.6, "TenementLamp": 1.0},
    "T2B.12b": {"SavedBlockLamp": 1.0, "FireGlow": 0.2},
    "T3B.5b": {"HallChandelier": 0.8, "StreetLamp1990s": 1.0},
    "T3B.7b": {"GarageLamp": 1.0, "HallChandelier": 0.5},
    "T3B.12b": {"PlazaGlow": 1.2, "HallChandelier": 0.6},
    "T4B.4a": {"SiteFlood": 1.0, "OfficeLamp": 1.2},
    "T4B.5a": {"TrackMoon": 1.4, "SiteFlood": 0.4},
    "T4B.7a": {"TrackMoon": 1.0, "SiteFlood": 0.4},
    "T5B.4a": {"ArchiveLamp": 1.2, "CourthouseLamp": 0.6},
    "T5B.5a": {"ChambersLamp": 1.2, "ArchiveLamp": 0.6},
    "T5B.7a": {"CourthouseLamp": 1.0, "ChambersLamp": 0.6},
    "T6B.4b": {"StreetLamp": 1.0, "HouseLamp": 0.8},
    "T6B.5a": {"HouseLamp": 1.4, "StreetLamp": 0.6},
    "T6B.7a": {"HouseLamp": 1.0, "StreetLamp": 0.8},
    "T7B.4b": {"CityHallLamp": 0.8, "PlazaLamp": 1.2},
    "T7B.5a": {"GarageLamp": 1.2, "CityHallLamp": 0.6},
    "T7B.7a": {"PlazaLamp": 1.0, "CityHallLamp": 0.8},
    # Trials deepening 2 (Nov 21): +2 beats per trial. Every entry
    # reuses a light that already exists on that trial's map — the
    # Sight closes dim the fire / plaza / site to 0.2 and bring the
    # saved-block / podium lamp up, so both versions read in one shot.
    "T2B.12c": {"TenementLamp": 1.0, "SavedBlockLamp": 0.8},
    "T2B.12d": {"SavedBlockLamp": 1.2, "FireGlow": 0.2},
    "T3B.12c": {"PlazaGlow": 1.0, "HallChandelier": 0.8},
    "T3B.12d": {"PlazaGlow": 1.2, "HallChandelier": 0.5},
    "T4B.7b": {"SiteFlood": 0.8, "OfficeLamp": 1.0},
    "T4B.7c": {"TrackMoon": 1.2, "SiteFlood": 0.2},
    "T5B.7b": {"ChambersLamp": 1.0, "ArchiveLamp": 0.8},
    "T5B.7c": {"ArchiveLamp": 1.2, "CourthouseLamp": 0.6},
    "T6B.7b": {"HouseLamp": 1.0, "StreetLamp": 0.8},
    "T6B.7c": {"HouseLamp": 1.2, "StreetLamp": 0.4},
    "T7B.7b": {"GarageLamp": 0.8, "CityHallLamp": 1.0},
    "T7B.7c": {"PlazaLamp": 1.2, "CityHallLamp": 0.4},
    # Trials deepening 3 (Nov 21): +2 beats per trial. Every entry
    # reuses a light that already exists on that trial's map — the
    # morning-after beats keep the saved-block / plaza / site lamps
    # up, and the Sight closes dim the room lamp so the present
    # reads through the past in one shot.
    "T2B.12e": {"TenementLamp": 1.0, "SavedBlockLamp": 0.8},
    "T2B.12f": {"SavedBlockLamp": 1.2, "FireGlow": 0.2},
    "T3B.12e": {"PlazaGlow": 1.0, "HallChandelier": 0.8},
    "T3B.12f": {"PlazaGlow": 1.2, "HallChandelier": 0.4},
    "T4B.7d": {"SiteFlood": 0.8, "OfficeLamp": 1.0},
    "T4B.7e": {"TrackMoon": 1.2, "SiteFlood": 0.2},
    "T5B.7d": {"ChambersLamp": 1.0, "ArchiveLamp": 0.8},
    "T5B.7e": {"ArchiveLamp": 1.2, "CourthouseLamp": 0.6},
    "T6B.7d": {"HouseLamp": 1.0, "StreetLamp": 0.8},
    "T6B.7e": {"HouseLamp": 1.2, "StreetLamp": 0.4},
    "T7B.7d": {"GarageLamp": 0.8, "CityHallLamp": 1.0},
    "T7B.7e": {"PlazaLamp": 1.2, "CityHallLamp": 0.4},
    # Anchors: the bodega glows in 2010 (A2B.2), the house dims for the
    # shot (A3B.6) and the fixed point pushes back (A3B.7), the Chicago
    # apartment is gaslight-dark for the raid (A4B.3) and the desk lamp
    # is the only light for the ledger (A4B.7).
    "A2B.2": {"BodegaLamp": 1.5},
    "A2B.3": {"ShelfLamp": 1.4},
    "A3B.3": {"HouseLamp": 0.6, "StreetMoon": 1.2},
    "A3B.6": {"HouseLamp": 0.4},
    "A3B.7": {"HouseLamp": 0.3, "StreetMoon": 1.5},
    "A4B.3": {"ApartmentLamp": 0.5, "StreetLamp1900": 1.2},
    "A4B.7": {"ApartmentLamp": 1.6},
    # Anchors deepening 2 (Nov 21): +2 beats per anchor. The Sight
    # closes dim the room lamp and bring the street / moon up, so the
    # present reads through the past in one shot.
    "A2B.7d": {"BodegaLamp": 1.0, "ShelfLamp": 0.8},
    "A2B.7e": {"BodegaLamp": 0.4, "StreetLamp2010": 1.2},
    "A3B.6d": {"GardenLamp": 1.0, "HouseLamp": 0.6},
    "A3B.6e": {"HouseLamp": 0.4, "StreetMoon": 1.4},
    "A4B.7d": {"HallLamp": 1.0, "ApartmentLamp": 0.8},
    "A4B.7e": {"ApartmentLamp": 0.4, "StreetLamp1900": 1.2},
    # Anchors deepening 3 (Nov 21): +2 beats per anchor. The Sight
    # closes dim the room lamp and bring the street / moon up, so the
    # present reads through the past in one shot.
    "A2B.7f": {"BodegaLamp": 1.0, "ShelfLamp": 0.8},
    "A2B.7g": {"BodegaLamp": 0.4, "StreetLamp2010": 1.2},
    "A3B.6f": {"GardenLamp": 1.0, "HouseLamp": 0.6},
    "A3B.6g": {"HouseLamp": 0.4, "StreetMoon": 1.4},
    "A4B.7f": {"HallLamp": 1.0, "ApartmentLamp": 0.8},
    "A4B.7g": {"ApartmentLamp": 0.4, "StreetLamp1900": 1.2},
    # Trials / anchors deepening 4 (Nov 22): 18 new beat lights,
    # reusing lights already defined on each map.
    "T2B.12g": {"TenementLamp": 1.0, "SavedBlockLamp": 0.8},
    "T2B.12h": {"SavedBlockLamp": 1.2, "FireGlow": 0.2},
    "T3B.12g": {"PlazaGlow": 1.0, "HallChandelier": 0.8},
    "T3B.12h": {"PlazaGlow": 1.2, "HallChandelier": 0.4},
    "T4B.7f": {"SiteFlood": 0.8, "OfficeLamp": 1.0},
    "T4B.7g": {"TrackMoon": 1.2, "SiteFlood": 0.2},
    "T5B.7f": {"ChambersLamp": 1.0, "ArchiveLamp": 0.8},
    "T5B.7g": {"ArchiveLamp": 1.2, "CourthouseLamp": 0.6},
    "T6B.7f": {"HouseLamp": 1.0, "StreetLamp": 0.8},
    "T6B.7g": {"HouseLamp": 1.2, "StreetLamp": 0.4},
    "T7B.7f": {"GarageLamp": 0.8, "CityHallLamp": 1.0},
    "T7B.7g": {"PlazaLamp": 1.2, "CityHallLamp": 0.4},
    "A2B.7h": {"BodegaLamp": 1.0, "ShelfLamp": 0.8},
    "A2B.7i": {"BodegaLamp": 0.4, "StreetLamp2010": 1.2},
    "A3B.6h": {"GardenLamp": 1.0, "HouseLamp": 0.6},
    "A3B.6i": {"HouseLamp": 0.4, "StreetMoon": 1.4},
    "A4B.7h": {"HallLamp": 1.0, "ApartmentLamp": 0.8},
    "A4B.7i": {"ApartmentLamp": 0.4, "StreetLamp1900": 1.2},
    # Trials / anchors deepening 5 (Nov 22): 18 new beat lights,
    # reusing lights already defined on each map.
    "T2B.12i": {"TenementLamp": 0.8, "SavedBlockLamp": 1.0},
    "T2B.12j": {"SavedBlockLamp": 1.2, "FireGlow": 0.2},
    "T3B.12i": {"PlazaGlow": 1.0, "HallChandelier": 0.8},
    "T3B.12j": {"PlazaGlow": 1.2, "HallChandelier": 0.4},
    "T4B.7h": {"SiteFlood": 0.8, "OfficeLamp": 1.0},
    "T4B.7i": {"TrackMoon": 1.2, "SiteFlood": 0.2},
    "T5B.7h": {"ChambersLamp": 1.0, "ArchiveLamp": 0.8},
    "T5B.7i": {"ArchiveLamp": 1.2, "CourthouseLamp": 0.6},
    "T6B.7h": {"HouseLamp": 1.0, "StreetLamp": 0.8},
    "T6B.7i": {"HouseLamp": 1.2, "StreetLamp": 0.4},
    "T7B.7h": {"GarageLamp": 0.8, "CityHallLamp": 1.0},
    "T7B.7i": {"PlazaLamp": 1.2, "CityHallLamp": 0.4},
    "A2B.7j": {"BodegaLamp": 1.0, "ShelfLamp": 0.8},
    "A2B.7k": {"BodegaLamp": 0.4, "StreetLamp2010": 1.2},
    "A3B.6j": {"GardenLamp": 1.0, "HouseLamp": 0.6},
    "A3B.6k": {"HouseLamp": 0.4, "StreetMoon": 1.4},
    "A4B.7j": {"HallLamp": 1.0, "ApartmentLamp": 0.8},
    "A4B.7k": {"ApartmentLamp": 0.4, "StreetLamp1900": 1.2},
    # Trials / anchors deepening 6 (Nov 22): 14 new beat lights,
    # reusing lights already defined on each map.
    "T2B.10c": {"TenementLamp": 1.0, "FireGlow": 0.8},
    "T2B.10d": {"RooftopMoon": 1.0, "TenementLamp": 0.8},
    "T3B.10a": {"PlazaGlow": 1.0, "StreetLamp1990s": 0.8},
    "T4B.5b": {"OfficeLamp": 1.0, "SiteFlood": 0.8},
    "T4B.5c": {"SiteFlood": 1.0, "TrackMoon": 0.8},
    "T5B.5b": {"ChambersLamp": 1.0, "ArchiveLamp": 0.8},
    "T6B.5b": {"StreetLamp": 1.0, "HouseLamp": 0.8},
    "T7B.5b": {"GarageLamp": 1.0, "CityHallLamp": 0.8},
    "A2B.7l": {"BodegaLamp": 1.0, "ShelfLamp": 0.8},
    "A2B.7m": {"BodegaLamp": 0.8, "StreetLamp2010": 1.0},
    "A3B.6l": {"HouseLamp": 1.0, "GardenLamp": 0.8},
    "A3B.6m": {"StreetMoon": 1.0, "HouseLamp": 0.8},
    "A4B.7l": {"HallLamp": 1.0, "ApartmentLamp": 0.8},
    "A4B.7m": {"StreetLamp1900": 1.0, "HallLamp": 0.8},
    # Sprint 5 of the third 10 (Josh deepening 4): one entry per new
    # beat that has a light to boost on its map. JE.1b has none — the
    # gala map has no light label in all_labels, so no entry is
    # invented for it (validate_lighting only checks entries that
    # exist; it does not require one per beat).
    "J07.4a": {"SchoolFlicker": 1.8, "StreetMoon": 0.6},
    "J09.4a": {"SchoolFlicker": 1.2, "BodegaNeon": 0.8},
    "J9B.3a": {"StreetMoon": 1.2, "BillboardGlow": 0.6},
    "J10.8a": {"ConvoyHeadlights": 1.5, "HelicopterSpot": 0.8},
    "J12.3b": {"WarehouseLamp": 1.5, "BridgeMoon": 0.8},
    "J13B.2a": {"YardFlood": 1.5, "WarehouseLamp": 0.8},
    "J14.4a": {"ManholeLight": 1.8, "SewerLamp": 0.6},
    "J15.4a": {"GuardRoomLamp": 1.4, "LabGlow": 0.8},
    "J18.3b": {"StoreNeon": 1.5, "MiamiSun": 0.8},
    "J19.1a": {"LibraryLamp": 1.4, "MiamiSun": 0.8},
    # Sprint 5 of the fourth 10 (Josh deepening 5): one entry per
    # new beat, all using labels already on the same map. Both
    # objective beats get one too — the street (J13C.2a, Riverside)
    # and the stair (J16.3b, Campus) both have labels to boost.
    "J07.5a": {"SchoolFlicker": 1.5, "StreetMoon": 0.6},
    "J08.6a": {"HousePorchLamp": 1.0, "StreetMoon": 0.6},
    "J09.4b": {"SchoolFlicker": 1.2, "BodegaNeon": 0.8},
    "J9B.3b": {"StreetMoon": 1.2, "BillboardGlow": 0.6},
    "J10.8b": {"ConvoyHeadlights": 1.2, "HelicopterSpot": 0.8},
    "J11.2c": {"SewerLamp": 1.5, "ManholeLight": 0.8},
    "J12.3c": {"WarehouseLamp": 1.5, "BridgeMoon": 0.8},
    "J13.3c": {"YardFlood": 1.2, "WarehouseLamp": 0.8},
    "J13C.2a": {"HousePorchLamp": 1.0, "StreetMoon": 0.8},
    "J14.4b": {"ManholeLight": 1.8, "SewerLamp": 0.6},
    "J16.3b": {"GuardRoomLamp": 1.4, "LabGlow": 0.8},
    "J17.2b": {"LabGlow": 1.5, "GuardRoomLamp": 0.8},
    # Sprint 3 of the seventh 10 (Josh deepening 6): one entry per
    # new beat, all using labels already on the same map.
    "J09.4c": {"SchoolFlicker": 1.2, "BodegaNeon": 0.8},
    "J12.3d": {"WarehouseLamp": 1.5, "BridgeMoon": 0.8},
    "J13B.2b": {"YardFlood": 1.5, "WarehouseLamp": 0.8},
    "J13B.2c": {"YardFlood": 1.5, "WarehouseLamp": 0.8},
    "J13B.2d": {"YardFlood": 1.5, "WarehouseLamp": 0.8},
    "J13B.2e": {"YardFlood": 1.5, "WarehouseLamp": 0.8},
    "J13C.3a": {"HousePorchLamp": 1.0, "StreetMoon": 0.8},
    "J13C.3b": {"HousePorchLamp": 1.0, "StreetMoon": 0.8},
    "J13C.3c": {"HousePorchLamp": 1.0, "StreetMoon": 0.8},
    "J13C.3d": {"HousePorchLamp": 1.0, "StreetMoon": 0.8},
    "J13C.3e": {"HousePorchLamp": 1.0, "StreetMoon": 0.8},
    "J18.3c": {"StoreNeon": 1.5, "MiamiSun": 0.8},

}


def kind_for(label):
    if label in DIRECTIONAL_LABELS:
        return "directional"
    if label in SPOT_LABELS:
        return "spot"
    return "point"


def light_plan(map_name, lights):
    """Pure: LIGHTS entries -> spawn specs. `lights` is a list of
    (label, loc, kelvin, cd, radius) — the shape in intro_levels.LIGHTS
    and hub_levels.LIGHTS. Raises ValueError on a bad entry."""
    plan = []
    seen = set()
    for entry in lights:
        if len(entry) != 5:
            raise ValueError("%s light entry %r is not (label, loc, kelvin, cd, radius)" % (map_name, entry))
        label, loc, kelvin, cd, radius = entry
        if label in seen:
            raise ValueError("%s has two lights called %s" % (map_name, label))
        seen.add(label)
        if not (1500 <= kelvin <= 12000):
            raise ValueError("%s light %s kelvin %s out of range" % (map_name, label, kelvin))
        if cd <= 0 or radius <= 0:
            raise ValueError("%s light %s has cd %s / radius %s" % (map_name, label, cd, radius))
        kind = kind_for(label)
        target = None
        if kind == "spot":
            target = (loc[0], loc[1], 0) if label == "PortalCore" else (loc[0] - 500, loc[1], 0)
        plan.append({"map": map_name, "label": label, "loc": tuple(loc),
                     "kelvin": kelvin, "cd": float(cd), "radius": float(radius),
                     "kind": kind, "target": target})
    return plan


def beat_light_plan(map_name, beat_id, lights):
    """Pure: [(label, base cd, multiplier, new cd)] for a beat's lights.
    Beats with no entry return every light at 1.0 (no change)."""
    plan = light_plan(map_name, lights)
    mults = BEAT_LIGHTS.get(beat_id, {})
    out = []
    for spec in plan:
        mult = float(mults.get(spec["label"], 1.0))
        out.append((spec["label"], spec["cd"], mult, spec["cd"] * mult))
    return out


def _set_light_props(comp, spec):
    """Intensity / temperature / radius on a light component, across the
    UE-version property names (same pattern as util.set_prop)."""
    from . import util as U
    try:
        comp.set_mobility(unreal.ComponentMobility.MOVABLE)
    except Exception:
        pass
    U.set_prop(comp, "intensity_units", unreal.LightUnits.CANDELAS, quiet=True)
    U.set_prop(comp, "intensity", float(spec["cd"]))
    U.set_prop(comp, "use_temperature", True, quiet=True)
    U.set_prop(comp, "temperature", float(spec["kelvin"]), quiet=True)
    U.set_prop(comp, "attenuation_radius", float(spec["radius"]), quiet=True)
    U.set_prop(comp, "cast_shadows", spec["kind"] != "point", quiet=True)
    U.set_prop(comp, "volumetric_scattering_intensity", 0.5, quiet=True)


def _spawn_light(spec):
    """Spawn one light actor for a plan spec. Returns the actor or None."""
    from . import util as U
    label = spec["label"]
    loc = spec["loc"]
    kind = spec["kind"]
    if kind == "directional":
        a = U.spawn(unreal.DirectionalLight, (loc[0], loc[1], 3000), (-60, 0, 0),
                    label, "Lights")
        comp = U.component(a, unreal.DirectionalLightComponent)
    elif kind == "spot":
        target = spec["target"] or (loc[0], loc[1], 0)
        pitch = -90.0 if target[2] == 0 and target[0] == loc[0] else -45.0
        a = U.spawn(unreal.SpotLight, loc, (pitch, 0, 0), label, "Lights")
        comp = U.component(a, unreal.SpotLightComponent)
        U.set_prop(comp, "inner_cone_angle", 30.0, quiet=True)
        U.set_prop(comp, "outer_cone_angle", 60.0, quiet=True)
    else:
        a = U.spawn(unreal.PointLight, loc, (0, 0, 0), label, "Lights")
        comp = U.component(a, unreal.PointLightComponent)
    if comp is not None:
        _set_light_props(comp, spec)
    try:
        tags = list(a.get_editor_property("tags") or [])
        tags += [unreal.Name("ECHO.Light"), unreal.Name("ECHO.Light." + spec["map"]),
                 unreal.Name("ECHO.Light." + spec["label"])]
        a.set_editor_property("tags", tags)
    except Exception as exc:
        U.warn("light tagging %s: %s" % (label, exc))
    return a


def apply_lights(w, map_name, lights):
    """Editor: spawn every light in the plan. Returns the spawned actors.
    Safe to call twice — existing ECHO.Light actors for this map are
    hidden first, so a rebuild does not double the lights."""
    if unreal is None:
        return []
    from . import util as U
    plan = light_plan(map_name, lights)
    try:
        existing = unreal.GameplayStatics.get_all_actors_with_tag(
            w, unreal.Name("ECHO.Light." + map_name)) or []
        for a in existing:
            try:
                a.set_actor_hidden_in_game(True)
            except Exception:
                pass
    except Exception:
        pass
    spawned = []
    for spec in plan:
        try:
            spawned.append(_spawn_light(spec))
        except Exception as exc:
            U.warn("light %s (%s): %s" % (spec["label"], map_name, exc))
    U.log("lights applied: %s (%d lights)" % (map_name, len(spawned)))
    return spawned


def apply_beat(w, map_name, beat_id, lights):
    """Editor: retune the map's spawned lights for a beat. Returns the
    [(label, multiplier, new cd)] actually applied (empty offline)."""
    if unreal is None or w is None:
        return []
    from . import util as U
    plan = beat_light_plan(map_name, beat_id, lights)
    applied = []
    for label, _base, mult, new_cd in plan:
        if mult == 1.0:
            continue
        try:
            actors = unreal.GameplayStatics.get_all_actors_with_tag(
                w, unreal.Name("ECHO.Light." + label)) or []
        except Exception:
            actors = []
        for a in actors:
            comp = (U.component(a, unreal.PointLightComponent)
                    or U.component(a, unreal.SpotLightComponent)
                    or U.component(a, unreal.DirectionalLightComponent))
            if comp is not None:
                U.set_prop(comp, "intensity", float(new_cd), quiet=True)
                applied.append((label, mult, new_cd))
    if applied:
        U.log("beat lights %s: %s" % (beat_id, applied))
    return applied


def validate_lighting(intro_lights, hub_lights, intro_beats, quest_beats,
                      josh_beats=(), josh_lights=None, trials_beats=(), trials_lights=None,
                      anchors_beats=(), anchors_lights=None,
                      historic_beats=(), historic_lights=None,
                      rivers_beats=(), rivers_lights=None):
    """Offline checks. Returns a list of error strings (empty = ok)."""
    errors = []
    for map_name, lights in (josh_lights or {}).items():
        try:
            plan = light_plan(map_name, lights)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        try:
            from . import josh_beats as JB
            bounds = JB.MAP_BOUNDS.get(map_name)
        except Exception:
            bounds = None
        if bounds:
            for spec in plan:
                x, y, _z = spec["loc"]
                if not (bounds[0] <= x <= bounds[1] and bounds[2] <= y <= bounds[3]):
                    errors.append("josh light %s (%s) is outside %s" % (spec["label"], map_name, bounds))
    for map_name, lights in intro_lights.items():
        try:
            plan = light_plan(map_name, lights)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        bounds = None
        try:
            from . import intro_beats as IB
            bounds = IB.MAP_BOUNDS.get(map_name)
        except Exception:
            bounds = None
        if bounds:
            for spec in plan:
                x, y, _z = spec["loc"]
                if not (bounds[0] <= x <= bounds[1] and bounds[2] <= y <= bounds[3]):
                    errors.append("intro light %s (%s) is outside %s" % (spec["label"], map_name, bounds))
    try:
        plan = light_plan("L_Hub_Lakemont", hub_lights)
    except ValueError as exc:
        errors.append(str(exc))
        plan = []
    try:
        from . import quest_beats as QB
        bounds = QB.MAP_BOUNDS[QB.MAP_HUB]
        for spec in plan:
            x, y, _z = spec["loc"]
            if not (bounds[0] <= x <= bounds[1] and bounds[2] <= y <= bounds[3]):
                errors.append("hub light %s is outside the hub bounds" % spec["label"])
    except Exception as exc:
        errors.append("hub light bounds check failed: %s" % exc)
    for map_name, lights in (trials_lights or {}).items():
        try:
            plan = light_plan(map_name, lights)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        try:
            from . import trials_beats as TB
            bounds = TB.MAP_BOUNDS.get(map_name)
        except Exception:
            bounds = None
        if bounds:
            for spec in plan:
                x, y, _z = spec["loc"]
                if not (bounds[0] <= x <= bounds[1] and bounds[2] <= y <= bounds[3]):
                    errors.append("trials light %s (%s) is outside %s" % (spec["label"], map_name, bounds))
    for map_name, lights in (anchors_lights or {}).items():
        try:
            plan = light_plan(map_name, lights)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        try:
            from . import anchors_beats as AB
            bounds = AB.MAP_BOUNDS.get(map_name)
        except Exception:
            bounds = None
        if bounds:
            for spec in plan:
                x, y, _z = spec["loc"]
                if not (bounds[0] <= x <= bounds[1] and bounds[2] <= y <= bounds[3]):
                    errors.append("anchors light %s (%s) is outside %s" % (spec["label"], map_name, bounds))
    # Sprint 4: historic maps have beat-light entries too (H1B.7a etc.).
    for map_name, lights in (historic_lights or {}).items():
        try:
            plan = light_plan(map_name, lights)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        try:
            from . import historic_beats as HB
            bounds = HB.MAP_BOUNDS.get(map_name)
        except Exception:
            bounds = None
        if bounds:
            for spec in plan:
                x, y, _z = spec["loc"]
                if not (bounds[0] <= x <= bounds[1] and bounds[2] <= y <= bounds[3]):
                    errors.append("historic light %s (%s) is outside %s" % (spec["label"], map_name, bounds))
    known_beats = {b["id"] for b in intro_beats} | {b["id"] for b in quest_beats} | {b["id"] for b in josh_beats} | {b["id"] for b in trials_beats} | {b["id"] for b in anchors_beats} | {b["id"] for b in historic_beats} | {b["id"] for b in rivers_beats}
    all_labels = set()
    for lights in list(intro_lights.values()) + [hub_lights] + list((josh_lights or {}).values()) + list((trials_lights or {}).values()) + list((anchors_lights or {}).values()) + list((historic_lights or {}).values()) + list((rivers_lights or {}).values()):
        for entry in lights:
            all_labels.add(entry[0])
    for bid, mults in BEAT_LIGHTS.items():
        if bid not in known_beats:
            errors.append("BEAT_LIGHTS names unknown beat %s" % bid)
        for label, mult in mults.items():
            if label not in all_labels:
                errors.append("BEAT_LIGHTS %s names unknown light %s" % (bid, label))
            if not (0.0 < mult <= 2.5):
                errors.append("BEAT_LIGHTS %s/%s multiplier %s out of range" % (bid, label, mult))
    return errors
