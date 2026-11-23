// ECHO game module — build rules (Unreal 5.8).
//
// This is the first real C++ in the project. Everything before it was
// Python directors (data + scripting) driving the stock Third Person
// Blueprint. This module owns the gameplay code: character movement,
// interaction, the game mode / timeline state machine, the C++ save
// and its JSON loader (code sprint 4 — see Docs/cpp-save-converter.md),
// the time-travel manager, and combat (code sprint 2 — see
// Docs/cpp-combat.md). Enemy AI is in C++ too (code sprint 3 — see
// Docs/cpp-ai.md); cinematics stay Python directors until later code
// sprints (see Docs/cpp-module.md).

using UnrealBuildTool;

public class ECHO : ModuleRules
{
	public ECHO(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

		PublicDependencyModuleNames.AddRange(new string[]
		{
			"Core",
			"CoreUObject",
			"Engine",
			"InputCore",
			"EnhancedInput",
			"GameplayTasks",
			"AIModule",
			"UMG",
			"Json",
			// Niagara (code sprint 16): the smoke hook spawns a
			// UNiagaraComponent when a Niagara system is assigned
			// (the Cascade UParticleSystem is the fallback). The
			// Niagara plugin must be enabled in the project — it
			// is on by default in UE 5.8 template projects; if
			// the editor reports the module missing, enable the
			// Niagara plugin and regenerate project files.
			"Niagara",
			// LevelSequence + MovieScene (code sprint 17): the
			// cinematic director plays the 4 referenced
			// sequences through a ULevelSequencePlayer. The
			// LevelSequence plugin must be enabled in the
			// project — it is on by default in UE 5.8 template
			// projects (Sequencer); if the editor reports the
			// module missing, enable the LevelSequence plugin
			// and regenerate project files.
			"LevelSequence",
			"MovieScene",
			// GeometryCollectionEngine (code sprint 18): the
			// set-piece destruction hook fractures
			// UGeometryCollectionComponent actors. The Chaos /
			// Geometry Collection plugin must be enabled in
			// the project — it is on by default in UE 5.8
			// template projects; if the editor reports the
			// module missing, enable the Geometry Collection
			// plugin and regenerate project files.
			"GeometryCollectionEngine"
		});

		// No private-only dependencies yet. Slate/SlateCore get added
		// here when the first native UMG widget is written (code sprint
		// for menus/save screens), not before.
		PrivateDependencyModuleNames.AddRange(new string[] { });
	}
}
