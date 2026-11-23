// ECHO game module — build rules (Unreal 5.8).
//
// This is the first real C++ in the project. Everything before it was
// Python directors (data + scripting) driving the stock Third Person
// Blueprint. This module owns the gameplay code: character movement,
// interaction, the game mode / timeline state machine, the C++ save,
// the time-travel manager, and combat (code sprint 2 — see
// Docs/cpp-combat.md). AI patrols and cinematics stay Python
// directors until later code sprints (see Docs/cpp-module.md).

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
			"UMG"
		});

		// No private-only dependencies yet. Slate/SlateCore get added
		// here when the first native UMG widget is written (code sprint
		// for menus/save screens), not before.
		PrivateDependencyModuleNames.AddRange(new string[] { });
	}
}
