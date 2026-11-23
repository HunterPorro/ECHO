// Encounter data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_encounter_data.py
// Mirrors the Python directors: 72 encounter specs, 72 cover
// points across 28 maps, one fairness entry per encounter.

#include "EchoEncounterData.h"

const TMap<FName, FEchoEncounterSpec>& FEchoEncounterData::GetEncounterSpecs()
{
	static TMap<FName, FEchoEncounterSpec> Specs = BuildEncounterSpecs();
	return Specs;
}

const FEchoEncounterSpec* FEchoEncounterData::FindEncounterSpec(FName EncounterId)
{
	return GetEncounterSpecs().Find(EncounterId);
}

const TMap<FName, TArray<FEchoCoverPoint>>& FEchoEncounterData::GetCoverPoints()
{
	static TMap<FName, TArray<FEchoCoverPoint>> Cover = BuildCoverPoints();
	return Cover;
}

const TArray<FEchoCoverPoint>* FEchoEncounterData::FindCoverPoints(FName MapName)
{
	return GetCoverPoints().Find(MapName);
}

TMap<FName, FEchoEncounterSpec> FEchoEncounterData::BuildEncounterSpecs()
{
	TMap<FName, FEchoEncounterSpec> Specs;
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch12_yard_stealth"));
		Spec.BeatId = FName(TEXT("J12.1"));
		Spec.MapName = FName(TEXT("L_Josh_FAR"));
		Spec.Chapter = FName(TEXT("12"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Crate")), FName(TEXT("Cover_Barrel"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J12.1"));
		Spec.Fairness.VisibleCue = TEXT("The yard patrol walks 2 waypoints; a second patrol joins the fence line on Hard.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Crate -- being seen resets to J12.1, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch13_last_stand"));
		Spec.BeatId = FName(TEXT("J13.1a"));
		Spec.MapName = FName(TEXT("L_Josh_FAR"));
		Spec.Chapter = FName(TEXT("13"));
		Spec.Kind = EEchoEncounterKind::Firefight;
		Spec.ShooterProfile = FName(TEXT("josh"));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1, 1};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_Crate")), FName(TEXT("Cover_Shelf"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J13.1a"));
		Spec.Fairness.VisibleCue = TEXT("FAR Leader: \"Covering fire -- go, now!\"");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Duck behind Cover_Crate -- the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch13_smoke_waypoints"));
		Spec.BeatId = FName(TEXT("J13.2"));
		Spec.MapName = FName(TEXT("L_Josh_FAR"));
		Spec.Chapter = FName(TEXT("13"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Shelf")), FName(TEXT("Cover_Crate"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J13.2"));
		Spec.Fairness.VisibleCue = TEXT("Smoke shortens sight to 1800 cm; a patrol crosses each waypoint on Standard+, two on Hard.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Shelf -- being seen resets to J13.2, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch14_manhole_route"));
		Spec.BeatId = FName(TEXT("J14.2"));
		Spec.MapName = FName(TEXT("L_Josh_Sewers"));
		Spec.Chapter = FName(TEXT("14"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Pipe")), FName(TEXT("Cover_Grate"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J14.2"));
		Spec.Fairness.VisibleCue = TEXT("A squad sweep crosses the manhole on Standard+; on Story the street above is empty.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Pipe -- being seen resets to J14.2, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch14_sewer_water"));
		Spec.BeatId = FName(TEXT("J14.3"));
		Spec.MapName = FName(TEXT("L_Josh_Sewers"));
		Spec.Chapter = FName(TEXT("14"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Junction")), FName(TEXT("Cover_Pipe"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J14.3"));
		Spec.Fairness.VisibleCue = TEXT("One guard walks the junction on Standard+; on Hard a second guard walks the far pipe.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Junction -- being seen resets to J14.3, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch17_confrontation_patrol"));
		Spec.BeatId = FName(TEXT("J17.1"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("17"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Pillar")), FName(TEXT("Cover_Crate"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J17.1"));
		Spec.Fairness.VisibleCue = TEXT("A guard patrol sweeps the hall behind Rivers on Standard+; on Story the hall is empty and the confrontation is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Pillar -- being seen resets to J17.1, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch19_hallway_run"));
		Spec.BeatId = FName(TEXT("J19.3"));
		Spec.MapName = FName(TEXT("L_Miami1989"));
		Spec.Chapter = FName(TEXT("19"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Column")), FName(TEXT("Cover_Locker"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J19.3"));
		Spec.Fairness.VisibleCue = TEXT("Firing behind you the whole way; a squad member enters the hall on Hard and cuts the first waypoint off.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Column -- being seen resets to J19.3, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch19_social_stealth"));
		Spec.BeatId = FName(TEXT("J19.1"));
		Spec.MapName = FName(TEXT("L_Miami1989"));
		Spec.Chapter = FName(TEXT("19"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Locker")), FName(TEXT("Cover_Bench"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J19.1"));
		Spec.Fairness.VisibleCue = TEXT("A prefect patrols the hall; asking a student in the open on Standard+ draws his eye.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Locker -- being seen resets to J19.1, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE2_ch9_textbook_sight"));
		Spec.BeatId = FName(TEXT("J09.4"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("9"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Car")), FName(TEXT("Cover_Wall"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J09.4"));
		Spec.Fairness.VisibleCue = TEXT("One patrol crosses the schoolyard on Standard+; on Story the yard is empty and the sight hold is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Car -- being seen resets to J09.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch10_heli_cover"));
		Spec.BeatId = FName(TEXT("J10.7"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("10"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Dumpster")), FName(TEXT("Cover_Wall"))};
		Spec.DetectionRangeCm = 2200.0f;
		Spec.DetectionConeDeg = 60.0f;
		Spec.CheckpointBeat = FName(TEXT("J10.7"));
		Spec.Fairness.VisibleCue = TEXT("The helicopter spotlight is a wide cone (2200 cm, 60 deg); it sweeps the yard on Normal+, twice as fast on Hard.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Dumpster -- being seen resets to J10.7, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch10_pit_flip"));
		Spec.BeatId = FName(TEXT("J10.4"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("10"));
		Spec.Kind = EEchoEncounterKind::Firefight;
		Spec.ShooterProfile = FName(TEXT("squad"));
		Spec.WeaponId = FName(TEXT("squad_rifle"));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1, 1};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_Car")), FName(TEXT("Cover_Wall"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J10.4"));
		Spec.Fairness.VisibleCue = TEXT("Dylan: \"Gunner, on the escort -- clear him first!\"");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Duck behind Cover_Car -- the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch13_knife_talk"));
		Spec.BeatId = FName(TEXT("J13.3"));
		Spec.MapName = FName(TEXT("L_Josh_FAR"));
		Spec.Chapter = FName(TEXT("13"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Crate")), FName(TEXT("Cover_Shelf"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J13.3"));
		Spec.Fairness.VisibleCue = TEXT("A squad patrol closes on the talk; on Hard the patrol is two, and the 10 s timer runs at 7.5 s.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Crate -- being seen resets to J13.3, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch15_keycard_lift"));
		Spec.BeatId = FName(TEXT("J15.2"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("15"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Desk")), FName(TEXT("Cover_Cabinet"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J15.2"));
		Spec.Fairness.VisibleCue = TEXT("The guard patrols the guard room; a second guard joins the corridor on Hard.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Desk -- being seen resets to J15.2, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch15_last_call"));
		Spec.BeatId = FName(TEXT("J15.3a"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("15"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Pillar")), FName(TEXT("Cover_Crate"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J15.3a"));
		Spec.Fairness.VisibleCue = TEXT("A guard patrol sweeps the hall outside on Normal+; on Story the hall is empty and the call is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Pillar -- being seen resets to J15.3a, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch2_home_dark"));
		Spec.BeatId = FName(TEXT("R01"));
		Spec.MapName = FName(TEXT("L_Intro_RiversHome"));
		Spec.Chapter = FName(TEXT("2"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Sofa")), FName(TEXT("Cover_Doorframe"))};
		Spec.DetectionRangeCm = 1600.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("R01"));
		Spec.Fairness.VisibleCue = TEXT("The dark shortens sight to 1600 cm; a burglar sweeps each room on Normal+, two sweep on Hard.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Sofa -- being seen resets to R01, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch2_the_call"));
		Spec.BeatId = FName(TEXT("R01a"));
		Spec.MapName = FName(TEXT("L_Intro_RiversHome"));
		Spec.Chapter = FName(TEXT("2"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Doorframe")), FName(TEXT("Cover_KitchenCounter"))};
		Spec.DetectionRangeCm = 1600.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("R01a"));
		Spec.Fairness.VisibleCue = TEXT("One burglar sweeps the hall on Normal+; on Story the hall is empty and the call is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Doorframe -- being seen resets to R01a, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch6b_rooftop_chase"));
		Spec.BeatId = FName(TEXT("T2B.3"));
		Spec.MapName = FName(TEXT("L_Trial2_Riverside1978"));
		Spec.Chapter = FName(TEXT("6b"));
		Spec.Kind = EEchoEncounterKind::StealthToFirefight;
		Spec.ShooterProfile = FName(TEXT("rivers"));
		Spec.WeaponId = FName(TEXT("rivers_pistol"));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1, 1};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_Chimney")), FName(TEXT("Cover_WaterTank"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("T2B.3"));
		Spec.Fairness.VisibleCue = TEXT("The lookout watches the third roof; on Hard a second lookout watches the second roof too.");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Break contact to Cover_Chimney -- being seen early resets to T2B.3; if the fight starts, ducking behind it ends it.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE3_ch6b_second_can"));
		Spec.BeatId = FName(TEXT("T2B.6b"));
		Spec.MapName = FName(TEXT("L_Trial2_Riverside1978"));
		Spec.Chapter = FName(TEXT("6b"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Stairwell")), FName(TEXT("Cover_TenantDoor"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("T2B.6b"));
		Spec.Fairness.VisibleCue = TEXT("Smoke shortens sight to 1800 cm; the arsonist crosses the hall on Normal+, twice on Hard.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Stairwell -- being seen resets to T2B.6b, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_ch11_sewer_plan"));
		Spec.BeatId = FName(TEXT("J11.3"));
		Spec.MapName = FName(TEXT("L_Josh_Sewers"));
		Spec.Chapter = FName(TEXT("11"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Pipe")), FName(TEXT("Cover_Junction"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J11.3"));
		Spec.Fairness.VisibleCue = TEXT("A guard patrols the junction on Normal+; on Hard a second guard holds the grate, and the talk is held from behind the pipe.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Pipe -- being seen resets to J11.3, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_ch11b_jump_cars"));
		Spec.BeatId = FName(TEXT("J11B.3"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("11b"));
		Spec.Kind = EEchoEncounterKind::StealthToFirefight;
		Spec.ShooterProfile = FName(TEXT("josh"));
		Spec.WeaponId = FName(TEXT("josh_pistol"));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1, 1};
		Spec.HardWaves = {1, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_Car")), FName(TEXT("Cover_Dumpster"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J11B.3"));
		Spec.Fairness.VisibleCue = TEXT("The spotter watches the next car; on Hard a second spotter watches the car behind, and the jump is made between their cones.");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Break contact to Cover_Car -- being seen early resets to J11B.3; if the fight starts, ducking behind it ends it.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_ch12_whisper"));
		Spec.BeatId = FName(TEXT("J12.1a"));
		Spec.MapName = FName(TEXT("L_Josh_FAR"));
		Spec.Chapter = FName(TEXT("12"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Crate")), FName(TEXT("Cover_Shelf"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J12.1a"));
		Spec.Fairness.VisibleCue = TEXT("A squad patrol sweeps the riverbank on Normal+; on Story the bank is empty and the whisper is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Crate -- being seen resets to J12.1a, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_ch17_lab_after"));
		Spec.BeatId = FName(TEXT("J17.2a"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("17"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Desk")), FName(TEXT("Cover_Pillar"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J17.2a"));
		Spec.Fairness.VisibleCue = TEXT("The guards sweep the lab on Normal+; on Hard a second guard holds the door, and the lab is crossed from desk to pillar between sweeps.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Desk -- being seen resets to J17.2a, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_ch6c_ledger"));
		Spec.BeatId = FName(TEXT("T3B.4"));
		Spec.MapName = FName(TEXT("L_Trial3_Midtown1990s"));
		Spec.Chapter = FName(TEXT("6c"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Banquette")), FName(TEXT("Cover_Podium"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("T3B.4"));
		Spec.Fairness.VisibleCue = TEXT("Fundraiser security passes the table on Normal+; on Hard a second guard holds the door, and the files are read from behind the banquette.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Banquette -- being seen resets to T3B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_ch7_photos"));
		Spec.BeatId = FName(TEXT("J07.2"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("7"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Car")), FName(TEXT("Cover_Wall"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J07.2"));
		Spec.Fairness.VisibleCue = TEXT("One patrol sweeps the street on Normal+; on Story the street is empty and the Sight hold is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Car -- being seen resets to J07.2, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_ch9_chalkboard"));
		Spec.BeatId = FName(TEXT("J09.2"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("9"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Wall")), FName(TEXT("Cover_Dumpster"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J09.2"));
		Spec.Fairness.VisibleCue = TEXT("The patrol passes the classroom door on Normal+; on Hard it passes twice, and the chalkboard is read from cover between passes.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Wall -- being seen resets to J09.2, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_chT4_plans"));
		Spec.BeatId = FName(TEXT("T4B.3"));
		Spec.MapName = FName(TEXT("L_Trial4_Elevated1960s"));
		Spec.Chapter = FName(TEXT("T4"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Girder")), FName(TEXT("Cover_Scaffold"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("T4B.3"));
		Spec.Fairness.VisibleCue = TEXT("A surveyor patrols the drafting room on Normal+; on Hard a second surveyor holds the stairs, and the swap is made from behind the girder.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Girder -- being seen resets to T4B.3, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE4_chT7_deal"));
		Spec.BeatId = FName(TEXT("T7B.3"));
		Spec.MapName = FName(TEXT("L_Trial7_CityHall"));
		Spec.Chapter = FName(TEXT("T7"));
		Spec.Kind = EEchoEncounterKind::StealthToFirefight;
		Spec.ShooterProfile = FName(TEXT("rivers"));
		Spec.WeaponId = FName(TEXT("rivers_pistol"));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1, 1};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_Desk")), FName(TEXT("Cover_Column"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("T7B.3"));
		Spec.Fairness.VisibleCue = TEXT("The mayor's guard sweeps the hall while the aide talks; on Hard a second guard holds the door, and the talk is held from behind the desk.");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Break contact to Cover_Desk -- being seen early resets to T7B.3; if the fight starts, ducking behind it ends it.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_ch13b_rig"));
		Spec.BeatId = FName(TEXT("J13B.1"));
		Spec.MapName = FName(TEXT("L_Josh_FAR"));
		Spec.Chapter = FName(TEXT("13b"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Crate")), FName(TEXT("Cover_Shelf"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J13B.1"));
		Spec.Fairness.VisibleCue = TEXT("Scavengers sweep the yard on Normal+; on Story the yard is empty and the rig is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Crate -- being seen resets to J13B.1, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_ch18_shoplift"));
		Spec.BeatId = FName(TEXT("J18.2"));
		Spec.MapName = FName(TEXT("L_Miami1989"));
		Spec.Chapter = FName(TEXT("18"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Locker")), FName(TEXT("Cover_Bench"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J18.2"));
		Spec.Fairness.VisibleCue = TEXT("The cashier watches the rack on Normal+; on Story she is fully on Charlie and the rack is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Locker -- being seen resets to J18.2, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_h21_frombork"));
		Spec.BeatId = FName(TEXT("H21B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Frombork1543"));
		Spec.Chapter = FName(TEXT("H21"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_StudyDesk")), FName(TEXT("Cover_TowerParapet"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H21B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent crosses the study on Normal+; on Hard a second agent holds the tower door, and the links are made from behind the desk between crossings.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_StudyDesk -- being seen resets to H21B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_h22_brno"));
		Spec.BeatId = FName(TEXT("H22B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Brno1865"));
		Spec.Chapter = FName(TEXT("H22"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_GardenWall")), FName(TEXT("Cover_PottingBench"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H22B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent walks the garden rows on Normal+; on Hard he walks them twice, and the order is worked out from behind the wall between passes.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_GardenWall -- being seen resets to H22B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_h23_paris"));
		Spec.BeatId = FName(TEXT("H23B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Paris1885"));
		Spec.Chapter = FName(TEXT("H23"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_LabBench")), FName(TEXT("Cover_Cabinet"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H23B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent moves through the lab on Normal+; on Hard a second agent holds the door, and the vial is picked from behind the bench.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_LabBench -- being seen resets to H23B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_h24_gombe"));
		Spec.BeatId = FName(TEXT("H24B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Gombe1960"));
		Spec.Chapter = FName(TEXT("H24"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_FallenLog")), FName(TEXT("Cover_Thicket"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H24B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent pushes through the clearing on Normal+; on Hard a second agent holds the trail, and the links are made from behind the log between passes.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_FallenLog -- being seen resets to H24B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_h25_silver"));
		Spec.BeatId = FName(TEXT("H25B.4"));
		Spec.MapName = FName(TEXT("L_Historic_SilverSpring1962"));
		Spec.Chapter = FName(TEXT("H25"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_StudyDesk")), FName(TEXT("Cover_Bookshelf"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H25B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent moves through the study on Normal+; on Hard he moves through it twice, and the order is worked out from behind the bookshelf between passes.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_StudyDesk -- being seen resets to H25B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_t5_ruling"));
		Spec.BeatId = FName(TEXT("T5B.3"));
		Spec.MapName = FName(TEXT("L_Trial5_Courthouse1980s"));
		Spec.Chapter = FName(TEXT("T5"));
		Spec.Kind = EEchoEncounterKind::StealthToFirefight;
		Spec.ShooterProfile = FName(TEXT("rivers"));
		Spec.WeaponId = FName(TEXT("rivers_pistol"));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1, 1};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_ArchiveShelf")), FName(TEXT("Cover_CourtBench"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("T5B.3"));
		Spec.Fairness.VisibleCue = TEXT("The clerk patrols the archive while Rivers swaps the ruling; on Hard a second clerk holds the chambers door, and the swap is made from behind the shelf.");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Break contact to Cover_ArchiveShelf -- being seen early resets to T5B.3; if the fight starts, ducking behind it ends it.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE5_t6_letter"));
		Spec.BeatId = FName(TEXT("T6B.3"));
		Spec.MapName = FName(TEXT("L_Trial6_Family1990s"));
		Spec.Chapter = FName(TEXT("T6"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_MovingVan")), FName(TEXT("Cover_PorchRail"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("T6B.3"));
		Spec.Fairness.VisibleCue = TEXT("The postman lingers on the street on Normal+; on Hard a neighbour watches from the porch too, and the swap is held from behind the van.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_MovingVan -- being seen resets to T6B.3, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_ch11_plan"));
		Spec.BeatId = FName(TEXT("J11.1"));
		Spec.MapName = FName(TEXT("L_Josh_Sewers"));
		Spec.Chapter = FName(TEXT("11"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Pipe")), FName(TEXT("Cover_Junction"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J11.1"));
		Spec.Fairness.VisibleCue = TEXT("A Squad patrol sweeps the junction on Normal+; on Story the junction is empty and the plan is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Pipe -- being seen resets to J11.1, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_ch14_manhole"));
		Spec.BeatId = FName(TEXT("J14.4"));
		Spec.MapName = FName(TEXT("L_Josh_Sewers"));
		Spec.Chapter = FName(TEXT("14"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Grate")), FName(TEXT("Cover_Pipe"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J14.4"));
		Spec.Fairness.VisibleCue = TEXT("A campus patrol passes above the manhole on Normal+; on Story the street is empty and the peek is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Grate -- being seen resets to J14.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_ch18_outfit"));
		Spec.BeatId = FName(TEXT("J18.1a"));
		Spec.MapName = FName(TEXT("L_Miami1989"));
		Spec.Chapter = FName(TEXT("18"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Locker")), FName(TEXT("Cover_Column"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J18.1a"));
		Spec.Fairness.VisibleCue = TEXT("The cashier watches the rack on Normal+; on Story she is fully on the window display and the rack is free.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Locker -- being seen resets to J18.1a, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_h26_alexandria"));
		Spec.BeatId = FName(TEXT("H26B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Alexandria300"));
		Spec.Chapter = FName(TEXT("H26"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_ScrollShelf")), FName(TEXT("Cover_Column"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H26B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent crosses the library on Normal+; on Hard a second agent holds the reading-room door, and the links are made from behind the shelf between crossings.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_ScrollShelf -- being seen resets to H26B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_h27_croton"));
		Spec.BeatId = FName(TEXT("H27B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Croton530"));
		Spec.Chapter = FName(TEXT("H27"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_SandTable")), FName(TEXT("Cover_Colonnade"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H27B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent walks the school on Normal+; on Hard he walks it twice, and the links are made from behind the sand table between passes.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_SandTable -- being seen resets to H27B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_h28_london"));
		Spec.BeatId = FName(TEXT("H28B.4"));
		Spec.MapName = FName(TEXT("L_Historic_London1928"));
		Spec.Chapter = FName(TEXT("H28"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_LabBench")), FName(TEXT("Cover_Cabinet"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H28B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent moves through the lab on Normal+; on Hard a second agent holds the door, and the plate is picked from behind the bench.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_LabBench -- being seen resets to H28B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_h29_pittsburgh"));
		Spec.BeatId = FName(TEXT("H29B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Pittsburgh1955"));
		Spec.Chapter = FName(TEXT("H29"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_TrialBench")), FName(TEXT("Cover_VialRack"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H29B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent moves through the hall on Normal+; on Hard a second agent holds the door, and the order is worked out from behind the bench between passes.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_TrialBench -- being seen resets to H29B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_h30_darkroom"));
		Spec.BeatId = FName(TEXT("H30B.4"));
		Spec.MapName = FName(TEXT("L_Historic_London1953"));
		Spec.Chapter = FName(TEXT("H30"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_DarkroomTray")), FName(TEXT("Cover_Shelf"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H30B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent moves through the darkroom on Normal+; on Hard a second agent holds the door, and the photograph is picked from behind the tray.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_DarkroomTray -- being seen resets to H30B.4, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE6_t2_alley"));
		Spec.BeatId = FName(TEXT("T2B.5"));
		Spec.MapName = FName(TEXT("L_Trial2_Riverside1978"));
		Spec.Chapter = FName(TEXT("6b"));
		Spec.Kind = EEchoEncounterKind::StealthToFirefight;
		Spec.ShooterProfile = FName(TEXT("rivers"));
		Spec.WeaponId = FName(TEXT("rivers_pistol"));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1, 1};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_Chimney")), FName(TEXT("Cover_Stairwell"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("T2B.5"));
		Spec.Fairness.VisibleCue = TEXT("The watcher patrols the alley while Rivers links the clues; on Hard a second watcher holds the stairwell, and the links are made from behind the chimney.");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Break contact to Cover_Chimney -- being seen early resets to T2B.5; if the fight starts, ducking behind it ends it.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_h31_boston"));
		Spec.BeatId = FName(TEXT("H31B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Boston1876"));
		Spec.Chapter = FName(TEXT("H31"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Workbench")), FName(TEXT("Cover_TelephoneBox"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H31B.4"));
		Spec.Fairness.VisibleCue = TEXT("The Squad's agent crosses the workshop in the open -- you see him enter through the side door before the first link.");
		Spec.Fairness.WarningSeconds = 5.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind the workbench -- being seen resets to the workbench, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_h32_menlo"));
		Spec.BeatId = FName(TEXT("H32B.4"));
		Spec.MapName = FName(TEXT("L_Historic_MenloPark1879"));
		Spec.Chapter = FName(TEXT("H32"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_LabBench")), FName(TEXT("Cover_Dynamo"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H32B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent moves through the lab past the dynamo -- visible the whole crossing, and the dynamo hums before he appears.");
		Spec.Fairness.WarningSeconds = 5.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind the lab bench -- being seen resets to the lab bench, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_h33_kittyhawk"));
		Spec.BeatId = FName(TEXT("H33B.4"));
		Spec.MapName = FName(TEXT("L_Historic_KittyHawk1903"));
		Spec.Chapter = FName(TEXT("H33"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Dune")), FName(TEXT("Cover_Hangar"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H33B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent walks the dunes in the open -- no cover on his side, and you see him coming over the ridge before he reaches the hangar.");
		Spec.Fairness.WarningSeconds = 6.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind the dune -- being seen resets to the dune, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_h34_harbour"));
		Spec.BeatId = FName(TEXT("H34B.4"));
		Spec.MapName = FName(TEXT("L_Historic_HarbourGrace1932"));
		Spec.Chapter = FName(TEXT("H34"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Crate")), FName(TEXT("Cover_FuelDrum"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H34B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent moves through the hangar past the fuel drums -- you hear his boots before you see him.");
		Spec.Fairness.WarningSeconds = 5.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind the crate -- being seen resets to the crate, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_h35_moon"));
		Spec.BeatId = FName(TEXT("H35B.4"));
		Spec.MapName = FName(TEXT("L_Historic_Moon1969"));
		Spec.Chapter = FName(TEXT("H35"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_LanderLeg")), FName(TEXT("Cover_Rock"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("H35B.4"));
		Spec.Fairness.VisibleCue = TEXT("The agent's suit lamp crosses the landing site -- the only moving light on the Moon, visible a long way off.");
		Spec.Fairness.WarningSeconds = 6.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind the lander leg -- being seen resets to the lander leg, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_hub_apprentice"));
		Spec.BeatId = FName(TEXT("Q_S3_APPRENTICE.B3"));
		Spec.MapName = FName(TEXT("L_Hub_Lakemont"));
		Spec.Chapter = FName(TEXT("S3"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_PressTable")), FName(TEXT("Cover_TypeCase"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("Q_S3_APPRENTICE.B3"));
		Spec.Fairness.VisibleCue = TEXT("The inspector walks the print shop floor in the open -- you see him through the press-room door before he reaches the press.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind the press table -- being seen resets to the press table, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_hub_captain"));
		Spec.BeatId = FName(TEXT("Q_S2_CAPTAIN.B3"));
		Spec.MapName = FName(TEXT("L_Hub_Lakemont"));
		Spec.Chapter = FName(TEXT("S2"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_LandingCrate")), FName(TEXT("Cover_PierPost"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("Q_S2_CAPTAIN.B3"));
		Spec.Fairness.VisibleCue = TEXT("The patrol sweeps the landing with a lamp -- the beam crosses the pier before the men do.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind the landing crate -- being seen resets to the landing crate, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_hub_icehouse"));
		Spec.BeatId = FName(TEXT("Q_S4_ICEHOUSE.B3"));
		Spec.MapName = FName(TEXT("L_Hub_Lakemont"));
		Spec.Chapter = FName(TEXT("S4"));
		Spec.Kind = EEchoEncounterKind::StealthToFirefight;
		Spec.ShooterProfile = FName(TEXT("josh"));
		Spec.WeaponId = FName(TEXT("josh_pistol"));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1, 1};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_IceBlock")), FName(TEXT("Cover_IcehouseDoor"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("Q_S4_ICEHOUSE.B3"));
		Spec.Fairness.VisibleCue = TEXT("The pair comes up the yard in the open, calling for the keeper -- you hear them before the hold starts.");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Break contact behind the ice block -- ducking ends the fight; the pair came for the ice, not for a body. Being seen early resets to the ice block, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE7_hub_undertaker"));
		Spec.BeatId = FName(TEXT("Q_S0_UNDERTAKER.B3"));
		Spec.MapName = FName(TEXT("L_Hub_Lakemont"));
		Spec.Chapter = FName(TEXT("S0"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_ParlourCounter")), FName(TEXT("Cover_Headstone"))};
		Spec.DetectionRangeCm = 1800.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("Q_S0_UNDERTAKER.B3"));
		Spec.Fairness.VisibleCue = TEXT("The Squad clerk crosses the square in the open, checking names off a list -- you see him before he sees the parlour.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind the parlour counter -- being seen resets to the parlour counter, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_campus_hall_clear"));
		Spec.BeatId = FName(TEXT("J15.3"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("15"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("Ava: \"Hall's clear -- go. Now.\"");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back out of the sight line -- being seen resets the beat, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_ch11_girder_fire"));
		Spec.BeatId = FName(TEXT("J11B.6"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("11b"));
		Spec.Kind = EEchoEncounterKind::StealthToFirefight;
		Spec.ShooterProfile = FName(TEXT("josh"));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {2};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2200.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J11B.6"));
		Spec.Fairness.VisibleCue = TEXT("The squad watches the girder from the platform; a slip is as loud as a gunshot (noise +100).");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Break contact out of the sight line -- being seen early resets the beat; if the fight starts, ducking ends it.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_ch11_sewer_guard"));
		Spec.BeatId = FName(TEXT("J11.2"));
		Spec.MapName = FName(TEXT("L_Josh_Sewers"));
		Spec.Chapter = FName(TEXT("11"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Pipe")), FName(TEXT("Cover_Junction"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J11.2"));
		Spec.Fairness.VisibleCue = TEXT("A second guard walks the junction lane on Standard+ (ping-pong patrol); on Story the lane is empty.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Pipe -- being seen resets to J11.2, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_ch15_hall_overwatch"));
		Spec.BeatId = FName(TEXT("J15.3"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("15"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Pillar")), FName(TEXT("Cover_Crate"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J15.3"));
		Spec.Fairness.VisibleCue = TEXT("Move only on Ava's call; a roaming squad member patrols the hall on Hard.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Pillar -- being seen resets to J15.3, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_ch15_tail_guard"));
		Spec.BeatId = FName(TEXT("J15.1"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("15"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Desk")), FName(TEXT("Cover_Cabinet"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J15.1"));
		Spec.Fairness.VisibleCue = TEXT("The guard walks 2 waypoints; a second patrol joins the hall on Hard.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back behind Cover_Desk -- being seen resets to J15.1, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_ch16_spider_nest"));
		Spec.BeatId = FName(TEXT("J16.1"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("16"));
		Spec.Kind = EEchoEncounterKind::Spider;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {FName(TEXT("Cover_Desk"))};
		Spec.DetectionRangeCm = 1600.0f;
		Spec.DetectionConeDeg = 90.0f;
		Spec.CheckpointBeat = FName(TEXT("J16.1"));
		Spec.Fairness.VisibleCue = TEXT("The spider's laser sweeps the room on an 8 s cycle -- the beam is visible the whole sweep.");
		Spec.Fairness.WarningSeconds = 8.0f;
		Spec.Fairness.EscapeRoute = TEXT("Hide behind Cover_Desk -- the spider cannot be shot; the beam passes in 8 s and the sweep starts again.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_ch16_stairwell_breach"));
		Spec.BeatId = FName(TEXT("J16.3"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("16"));
		Spec.Kind = EEchoEncounterKind::Firefight;
		Spec.ShooterProfile = FName(TEXT("josh"));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {2};
		Spec.NormalWaves = {2, 1};
		Spec.HardWaves = {2, 2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_Pillar")), FName(TEXT("Cover_Cabinet"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J16.3"));
		Spec.Fairness.VisibleCue = TEXT("Rivers: \"Up the stairs. I have the landing.\"");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Duck behind Cover_Pillar -- the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_ch8_ambush_rivers"));
		Spec.BeatId = FName(TEXT("J08.7"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("8"));
		Spec.Kind = EEchoEncounterKind::Firefight;
		Spec.ShooterProfile = FName(TEXT("rivers"));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {2};
		Spec.NormalWaves = {2};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {FName(TEXT("Cover_Car")), FName(TEXT("Cover_Dumpster"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J08.7"));
		Spec.Fairness.VisibleCue = TEXT("Rivers: \"Stay down. All of you.\"");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Duck behind Cover_Car -- the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_ch8_breach_clear"));
		Spec.BeatId = FName(TEXT("J08.1"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("8"));
		Spec.Kind = EEchoEncounterKind::Firefight;
		Spec.ShooterProfile = FName(TEXT("squad"));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {2};
		Spec.NormalWaves = {2, 1};
		Spec.HardWaves = {2, 2};
		Spec.CoverPoints = {FName(TEXT("Cover_Car")), FName(TEXT("Cover_Wall"))};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT("J08.1"));
		Spec.Fairness.VisibleCue = TEXT("Squad Leader: \"Door. Go, go, go.\"");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Duck behind Cover_Car -- the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_chicago_raid_aftermath"));
		Spec.BeatId = FName(TEXT("A4B.2"));
		Spec.MapName = FName(TEXT("L_Anchor_Chicago1900s"));
		Spec.Chapter = FName(TEXT("A4"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("The threat is visible before the beat starts.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back out of the sight line -- being seen resets the beat, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_elevator_long_ride"));
		Spec.BeatId = FName(TEXT("J16.2"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("16"));
		Spec.Kind = EEchoEncounterKind::Elevator;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {2, 2};
		Spec.NormalWaves = {2, 3, 2};
		Spec.HardWaves = {2, 3, 3, 2};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("The car is glass -- the squad on the next floor is visible before the wave starts.");
		Spec.Fairness.WarningSeconds = 6.0f;
		Spec.Fairness.EscapeRoute = TEXT("Duck -- the car moves; ducking through the waves clears them, then pick a floor.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_far_yard_holdout"));
		Spec.BeatId = FName(TEXT("J13.1"));
		Spec.MapName = FName(TEXT("L_Josh_FAR"));
		Spec.Chapter = FName(TEXT("13"));
		Spec.Kind = EEchoEncounterKind::Firefight;
		Spec.ShooterProfile = FName(TEXT("josh"));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {2};
		Spec.NormalWaves = {3};
		Spec.HardWaves = {3, 2};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("Dylan: \"On your left -- two of them.\"");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Duck out of the sight line -- the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_kyoto_inn_corridor"));
		Spec.BeatId = FName(TEXT("H3B.6"));
		Spec.MapName = FName(TEXT("L_Historic_Kyoto1867"));
		Spec.Chapter = FName(TEXT("H3"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("The threat is visible before the beat starts.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back out of the sight line -- being seen resets the beat, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_market_crossing"));
		Spec.BeatId = FName(TEXT("J9B.1a"));
		Spec.MapName = FName(TEXT("L_Josh_Riverside"));
		Spec.Chapter = FName(TEXT("9b"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("Dylan: \"Patrol's coming back. Crate -- drop it on my mark.\"");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back out of the sight line -- being seen resets the beat, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_miami_alley_watch"));
		Spec.BeatId = FName(TEXT("J18.3"));
		Spec.MapName = FName(TEXT("L_Miami1989"));
		Spec.Chapter = FName(TEXT("18"));
		Spec.Kind = EEchoEncounterKind::Stealth;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("The threat is visible before the beat starts.");
		Spec.Fairness.WarningSeconds = 4.0f;
		Spec.Fairness.EscapeRoute = TEXT("Fall back out of the sight line -- being seen resets the beat, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_spider_upper_sweep"));
		Spec.BeatId = FName(TEXT("J16.1a"));
		Spec.MapName = FName(TEXT("L_Josh_Campus"));
		Spec.Chapter = FName(TEXT("16"));
		Spec.Kind = EEchoEncounterKind::Spider;
		Spec.ShooterProfile = FName(TEXT(""));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {};
		Spec.NormalWaves = {};
		Spec.HardWaves = {};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("The spider's laser sweeps the room on an 8 s cycle -- the beam is visible the whole sweep.");
		Spec.Fairness.WarningSeconds = 8.0f;
		Spec.Fairness.EscapeRoute = TEXT("Hide -- the spider cannot be shot; the beam passes in 8 s and the sweep starts again.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_trial2_smoke_hall"));
		Spec.BeatId = FName(TEXT("T2B.10"));
		Spec.MapName = FName(TEXT("L_Trial2_Riverside1978"));
		Spec.Chapter = FName(TEXT("6b"));
		Spec.Kind = EEchoEncounterKind::Firefight;
		Spec.ShooterProfile = FName(TEXT("rivers"));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {1};
		Spec.HardWaves = {1, 1};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("Tyler: \"Smoke's thick -- I can't see him. Listen for him.\"");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Duck out of the sight line -- the fight is won by cover, not spraying; when the ammo runs out the director offers duck / run / hide, never a death.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	{
		FEchoEncounterSpec Spec;
		Spec.EncounterId = FName(TEXT("CE_trial3_garage_escape"));
		Spec.BeatId = FName(TEXT("T3B.9"));
		Spec.MapName = FName(TEXT("L_Trial3_Midtown1990s"));
		Spec.Chapter = FName(TEXT("6c"));
		Spec.Kind = EEchoEncounterKind::StealthToFirefight;
		Spec.ShooterProfile = FName(TEXT("rivers"));
		Spec.WeaponId = FName(TEXT(""));
		Spec.StoryWaves = {1};
		Spec.NormalWaves = {2};
		Spec.HardWaves = {2, 1};
		Spec.CoverPoints = {};
		Spec.DetectionRangeCm = 2000.0f;
		Spec.DetectionConeDeg = 55.0f;
		Spec.CheckpointBeat = FName(TEXT(""));
		Spec.Fairness.VisibleCue = TEXT("The threat is visible before the beat starts.");
		Spec.Fairness.WarningSeconds = 3.0f;
		Spec.Fairness.EscapeRoute = TEXT("Break contact out of the sight line -- being seen early resets the beat; if the fight starts, ducking ends it.");
		Specs.Add(Spec.EncounterId, Spec);
	}
	return Specs;
}

TMap<FName, TArray<FEchoCoverPoint>> FEchoEncounterData::BuildCoverPoints()
{
	TMap<FName, TArray<FEchoCoverPoint>> Cover;
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_ScrollShelf"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Column"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Alexandria300")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Workbench"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_TelephoneBox"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Boston1876")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_GardenWall"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_PottingBench"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Brno1865")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_SandTable"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Colonnade"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Croton530")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_StudyDesk"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_TowerParapet"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Frombork1543")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_FallenLog"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Thicket"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Gombe1960")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Crate"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_FuelDrum"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_HarbourGrace1932")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Dune"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Hangar"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_KittyHawk1903")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_LabBench"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Cabinet"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_London1928")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_DarkroomTray"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Shelf"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_London1953")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_LabBench"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Dynamo"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_MenloPark1879")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_LanderLeg"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Rock"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Moon1969")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_LabBench"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Cabinet"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Paris1885")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_TrialBench"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_VialRack"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_Pittsburgh1955")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_StudyDesk"));
			Point.Location = FVector(700.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Bookshelf"));
			Point.Location = FVector(1300.0f, 100.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Historic_SilverSpring1962")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_ParlourCounter"));
			Point.Location = FVector(1500.0f, 2200.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Headstone"));
			Point.Location = FVector(2000.0f, 2600.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_LandingCrate"));
			Point.Location = FVector(-2000.0f, -1600.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_PierPost"));
			Point.Location = FVector(-2400.0f, -2000.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_PressTable"));
			Point.Location = FVector(700.0f, 2000.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_TypeCase"));
			Point.Location = FVector(300.0f, 2400.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_IceBlock"));
			Point.Location = FVector(-700.0f, -2400.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_IcehouseDoor"));
			Point.Location = FVector(-300.0f, -2800.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Hub_Lakemont")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Sofa"));
			Point.Location = FVector(200.0f, 300.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Doorframe"));
			Point.Location = FVector(1200.0f, 0.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_KitchenCounter"));
			Point.Location = FVector(1600.0f, -600.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Intro_RiversHome")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Desk"));
			Point.Location = FVector(800.0f, 400.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Cabinet"));
			Point.Location = FVector(1200.0f, 400.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Pillar"));
			Point.Location = FVector(1600.0f, 0.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Crate"));
			Point.Location = FVector(400.0f, -800.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Josh_Campus")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Crate"));
			Point.Location = FVector(-800.0f, 200.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Shelf"));
			Point.Location = FVector(-1200.0f, -200.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Barrel"));
			Point.Location = FVector(0.0f, 600.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Josh_FAR")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Car"));
			Point.Location = FVector(-1000.0f, 800.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Wall"));
			Point.Location = FVector(1500.0f, -500.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Dumpster"));
			Point.Location = FVector(-2000.0f, 1500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Josh_Riverside")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Pipe"));
			Point.Location = FVector(-800.0f, 400.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Junction"));
			Point.Location = FVector(0.0f, -600.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Grate"));
			Point.Location = FVector(1200.0f, 800.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Josh_Sewers")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Locker"));
			Point.Location = FVector(1200.0f, 300.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Bench"));
			Point.Location = FVector(1800.0f, -300.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Column"));
			Point.Location = FVector(1500.0f, 600.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Miami1989")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Chimney"));
			Point.Location = FVector(800.0f, 400.0f, 600.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_WaterTank"));
			Point.Location = FVector(1500.0f, -800.0f, 600.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Parapet"));
			Point.Location = FVector(-1200.0f, 600.0f, 600.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Stairwell"));
			Point.Location = FVector(0.0f, 0.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_TenantDoor"));
			Point.Location = FVector(-800.0f, -400.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Trial2_Riverside1978")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Banquette"));
			Point.Location = FVector(1500.0f, -500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Podium"));
			Point.Location = FVector(1200.0f, 0.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Trial3_Midtown1990s")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Girder"));
			Point.Location = FVector(1000.0f, 0.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Scaffold"));
			Point.Location = FVector(1400.0f, 300.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Trial4_Elevated1960s")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_ArchiveShelf"));
			Point.Location = FVector(700.0f, -300.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_CourtBench"));
			Point.Location = FVector(1300.0f, -700.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Trial5_Courthouse1980s")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_MovingVan"));
			Point.Location = FVector(-300.0f, -700.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_PorchRail"));
			Point.Location = FVector(300.0f, -1200.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Trial6_Family1990s")), Points);
	}
	{
		TArray<FEchoCoverPoint> Points;
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Desk"));
			Point.Location = FVector(0.0f, 500.0f, 120.0f);
			Point.bHigh = false;
			Points.Add(Point);
		}
		{
			FEchoCoverPoint Point;
			Point.Label = FName(TEXT("Cover_Column"));
			Point.Location = FVector(600.0f, -200.0f, 120.0f);
			Point.bHigh = true;
			Points.Add(Point);
		}
		Cover.Add(FName(TEXT("L_Trial7_CityHall")), Points);
	}
	return Cover;
}
