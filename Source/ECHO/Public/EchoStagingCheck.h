// Runtime staging check for ECHO (Unreal 5.8).
//
// ECHO-CODE-45. A staged (packaged) build can only open the maps
// that were cooked into it — a map the game references but the cook
// skipped is a black screen at the worst moment (mid time-travel
// jump). This is the check Hunter runs inside a staged build to
// catch that before playing: it walks the ECHO_STAGES list
// (FEchoStagingData — the same 65 maps Config/DefaultGame.ini
// MapsToCook and Kit/BuildStaged.bat stage) and reports, per map,
// whether its cooked package is present in this build.
//
// How a map is "present": FPackageName::DoesPackageExist on
// /Game/ECHO/Maps/<MapName>. In a staged build that consults the
// cooked packages (the .pak); in the editor / PIE it consults the
// Content folder on disk, so the same call is also a quick
// "does this level asset exist yet" check while building levels.
// Either way a missing map is logged by name — the report's
// MissingMaps is the list to fix (cook the map, or remove it from
// the data tables that reference it), not a crash.
//
// What it does NOT do: cook anything, load any map (no OpenLevel,
// no asset load — a presence check only), or verify the map's
// contents (actors, directors, lighting). A map can be present and
// still be an empty greybox; presence is the packaging question
// only. It also does not check the maps the Python directors name
// but the C++ tables do not (there are none today — the Python-only
// names L_Historic_Saqqara, L_Hub, L_Trial1, L_Trial2_1978,
// L_Trial3_1990s, L_Trial4_1960s, L_Trial5_1980s, L_Trial6_1990s
// are runtime keys / editor shorthand, not levels — see
// Docs/cpp-packaging-stages.md §7).
//
// Usage: call UEchoStagingCheck::CheckStagedMaps() from a Blueprint
// (or the console via a Blueprint helper) in the staged build and
// read the report; or call IsMapStaged(MapName) for one map. The
// check is stateless and takes no Outer — it is a
// UBlueprintFunctionLibrary, not an owned object, so nothing has
// to create it in BeginPlay.

#pragma once

#include "CoreMinimal.h"
#include "Kismet/BlueprintFunctionLibrary.h"
#include "EchoStagingCheck.generated.h"

// One staging-check result: how many of the ECHO_STAGES maps are
// present in this build, and which ones are missing.
USTRUCT(BlueprintType)
struct FEchoStagingReport
{
	GENERATED_BODY()

	// Maps in the staged list (65 today).
	UPROPERTY(BlueprintReadOnly, Category = "ECHO|Staging")
	int32 TotalStaged = 0;

	// Of those, how many have a package present in this build.
	UPROPERTY(BlueprintReadOnly, Category = "ECHO|Staging")
	int32 PresentCount = 0;

	// Of those, how many have no package in this build.
	UPROPERTY(BlueprintReadOnly, Category = "ECHO|Staging")
	int32 MissingCount = 0;

	// The missing maps, in staged order. Empty means the build
	// has every map the game can open.
	UPROPERTY(BlueprintReadOnly, Category = "ECHO|Staging")
	TArray<FName> MissingMaps;
};

UCLASS()
class ECHO_API UEchoStagingCheck : public UBlueprintFunctionLibrary
{
	GENERATED_BODY()

public:
	// Walk the whole ECHO_STAGES list and report which staged
	// maps are present in this build. Logs one warning line per
	// missing map plus a summary line; returns the report so a
	// Blueprint can show it on screen.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Staging")
	static FEchoStagingReport CheckStagedMaps();

	// True when one map is in the ECHO_STAGES list (whether or
	// not its package is present in this build — staging is the
	// list, presence is the check).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Staging")
	static bool IsMapStaged(FName MapName);
};
