// Game instance for ECHO (Unreal 5.8).
//
// ECHO-CODE-14. The proper long-term home for the cross-level
// state the level loader has been carrying in process-lifetime
// statics since sprint 12: a hard OpenLevel destroys the
// time-travel manager and its loader with the old level, so the
// pending load and the return anchor have to live somewhere that
// survives level travel — and that is the GameInstance (it lives
// for the whole session, across every OpenLevel).
//
// The three fields are the loader's whole cross-level state:
//   - PendingLoadMapName — the map a load is waiting on (the new
//     level's game mode reports it finished via NotifyLevelLoaded).
//   - ReturnAnchorId — the anchor the player came from, or
//     NAME_None when they came from the present.
//   - ReturnMapName — the map the return loads.
//
// Wired in Config/DefaultEngine.ini (GameMapsSettings
// GameInstanceClass=/Script/ECHO.EchoGameInstance). The loader
// reads and writes these fields through GetEchoGameInstance; when
// the world's GameInstance is NOT this class (a test world, or a
// project that has not picked up the .ini yet), the loader falls
// back to its process-lifetime statics — same values, same rules,
// just the old home. The statics are the fallback, not a second
// source of truth: the loader never reads both, it reads the
// GameInstance first and the statics only when there is none.
//
// What lives here and what does NOT: only the loader's
// cross-level state. The campaign save (CurrentSave), the player
// settings (PlayerSettings), and the session difficulty still live
// on the game mode — the GameInstance is not a second save system,
// and nothing here is persisted to disk.

#pragma once

#include "CoreMinimal.h"
#include "Engine/GameInstance.h"
#include "EchoGameInstance.generated.h"

UCLASS()
class ECHO_API UEchoGameInstance : public UGameInstance
{
	GENERATED_BODY()

public:
	// The map a level load is waiting on, or NAME_None when no
	// load is pending. Set by the loader before OpenLevel, read
	// by NotifyLevelLoaded in the new level's BeginPlay.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Level")
	FName PendingLoadMapName = NAME_None;

	// The anchor the player came from (NAME_None when the
	// present), or NAME_None when no return was recorded.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Level")
	FName ReturnAnchorId = NAME_None;

	// The map the return loads (the return anchor's MapName, or
	// the present map from the save's chapter entry), or
	// NAME_None when no return was recorded.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Level")
	FName ReturnMapName = NAME_None;

	// Clear the pending load without firing anything (e.g.
	// quit-to-menu mid-load). The return anchor is untouched —
	// the player is still in the anchor level, and the return
	// stays valid until they use it. Same rule as
	// UEchoLevelLoader::ClearPendingLoad, which calls this.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Level")
	void ClearPendingLoad();
};
