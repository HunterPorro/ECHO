// ECHO game target (Unreal 5.8).

using UnrealBuildTool;
using System.Collections.Generic;

public class ECHOTarget : TargetRules
{
	public ECHOTarget(TargetInfo Target) : base(Target)
	{
		Type = TargetType.Game;
		DefaultBuildSettings = BuildSettingsVersion.Latest;
		IncludeOrderVersion = EngineIncludeOrderVersion.Latest;
		ExtraModuleNames.AddRange(new string[] { "ECHO" });
	}
}
