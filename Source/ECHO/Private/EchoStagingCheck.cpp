// Runtime staging check for ECHO (Unreal 5.8).
//
// ECHO-CODE-45. See the header for what this checks and what it
// does not. The one API shape to verify on the first compile is
// FPackageName::DoesPackageExist — see Docs/cpp-packaging-stages.md
// §8 #1.

#include "EchoStagingCheck.h"

#include "EchoStagingData.h"
#include "Misc/PackageName.h"

FEchoStagingReport UEchoStagingCheck::CheckStagedMaps()
{
	FEchoStagingReport Report;
	const TArray<FEchoStagedMap>& Staged = FEchoStagingData::GetStagedMaps();
	Report.TotalStaged = Staged.Num();

	for (const FEchoStagedMap& Entry : Staged)
	{
		// Maps live under /Game/ECHO/Maps/ (Config/DefaultEngine.ini
		// GameMapsSettings: EditorStartupMap / GameDefaultMap are
		// /Game/ECHO/Maps/L_Prologue_Gala). The package path is the
		// map name under that folder — no file extension, no _BuiltData.
		const FString PackagePath = FString::Printf(TEXT("/Game/ECHO/Maps/%s"), *Entry.MapName.ToString());
		if (FPackageName::DoesPackageExist(PackagePath))
		{
			++Report.PresentCount;
		}
		else
		{
			++Report.MissingCount;
			Report.MissingMaps.Add(Entry.MapName);
			UE_LOG(LogTemp, Warning, TEXT("[ECHO] Staged map missing from this build: %s (referenced by %s)"),
				*Entry.MapName.ToString(), *Entry.Sources);
		}
	}

	UE_LOG(LogTemp, Log, TEXT("[ECHO] Staging check: %d/%d staged maps present, %d missing"),
		Report.PresentCount, Report.TotalStaged, Report.MissingCount);
	return Report;
}

bool UEchoStagingCheck::IsMapStaged(FName MapName)
{
	return FEchoStagingData::IsStagedMap(MapName);
}
