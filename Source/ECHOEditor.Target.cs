// ECHO editor target (Unreal 5.8).

using UnrealBuildTool;
using System.Collections.Generic;

public class ECHOEditorTarget : TargetRules
{
	public ECHOEditorTarget(TargetInfo Target) : base(Target)
	{
		Type = TargetType.Editor;
		DefaultBuildSettings = BuildSettingsVersion.Latest;
		IncludeOrderVersion = EngineIncludeOrderVersion.Latest;
		ExtraModuleNames.AddRange(new string[] { "ECHO" });
	}
}
