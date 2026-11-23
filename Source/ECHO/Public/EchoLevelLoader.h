// Level loader for ECHO (Unreal 5.8).
//
// ECHO-CODE-12. Loads an anchor's map after a successful field-rig
// jump, and loads the map the player came from when they jump back.
// The jump itself (gates, headache, travelled flag) still lives on
// ATimeTravelManager — this loader only moves the player between
// levels, and it never re-implements the jump's gates.
//
// Why a separate object: the manager is an actor placed in a level,
// and a hard OpenLevel destroys it with the old level. The loader
// is a UObject the manager owns (CreateDefaultSubobject, the same
// shape as the set-piece director's convoy chase), so the loading
// code has one home and the manager keeps only the jump rules.
//
// What a load does, in order (LoadAnchorMap):
//   1. The manager's CanJumpToAnchor runs the jump gates — unknown
//      anchor, no field rig, blackout at headache 100, the A5 lock,
//      the entry-state gates. A refusal stops here: nothing is
//      loaded, nothing changes. The gates live in exactly one
//      place (the manager); this loader reuses them, it does not
//      copy them.
//   2. JumpToAnchor runs (headache +30, travelled_<anchor> flag,
//      CurrentAnchorId moves, OnAnchorJumped fires). When the
//      manager's bLoadLevelOnJump flag is on, the jump itself calls
//      LoadMapForAnchor at the end — LoadAnchorMap then has nothing
//      left to load. When the flag is off (a test harness that
//      jumps without loading a level), LoadAnchorMap loads the map
//      itself after the jump.
//   3. LoadMapForAnchor records the return anchor (the anchor left
//      behind — the manager's LastStableAnchorId — and its map, or
//      the present map from the save's chapter entry when the
//      player came from the present), broadcasts
//      OnLevelLoadStarted for the HUD loading screen, and calls
//      UGameplayStatics::OpenLevel with the anchor's MapName.
//
// LoadMapForAnchor deliberately does NOT re-run the jump gates:
// the jump has already succeeded and already added +30 headache,
// so a jump that landed at headache 100 would refuse its own load
// as a blackout if the gates ran again. The gates run once, in
// LoadAnchorMap / CanJumpToAnchor, before the headache is added.
//
// Cross-level state: a hard OpenLevel destroys the manager and
// this loader with the old level, so the pending load and the
// return anchor live in process-lifetime statics on this class
// (PendingLoadMapName, ReturnAnchorId, ReturnMapName). They are
// set by LoadMapForAnchor and read by NotifyLevelLoaded /
// ReturnToPreviousAnchor in the new level's manager. A custom
// GameInstance subclass is the proper long-term home for this
// state (a laptop step); the statics are the honest stand-in
// until then. ClearPendingLoad clears the pending load (e.g.
// quit-to-menu mid-load); the return anchor is NOT cleared by
// it — the player is still in the anchor level, and the return
// stays valid until they use it.
//
// What it does NOT do: decide whether a jump is allowed (the
// manager's gates), erase quests or move the macro state (a jump
// is a side visit — RequestTimelineShift owns the macro state),
// or load a level the anchor table does not know (unknown anchor
// ids and empty map names are refused with a log line, never a
// crash). It also does NOT fire OnLevelLoadFinished itself:
// OpenLevel returns after travel starts, not after the new level
// is ready, so the game mode calls NotifyLevelLoaded from its
// BeginPlay in the new level, and only a matching map name fires
// the finished delegate. The match uses EndsWith, because PIE
// prefixes the map name (UEDPIE_0_L_Anchor_Bodega2010).

#pragma once

#include "CoreMinimal.h"
#include "UObject/NoExportTypes.h"
#include "EchoLevelLoader.generated.h"

class ATimeTravelManager;

// Fired before the level load starts: the HUD shows its loading
// screen on this. The map name is the anchor's MapName.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnLevelLoadStarted, FName, MapName);

// Fired when the new level reports in (the game mode's BeginPlay
// calls NotifyLevelLoaded): the HUD hides its loading screen.
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnLevelLoadFinished, FName, MapName);

UCLASS(BlueprintType)
class ECHO_API UEchoLevelLoader : public UObject
{
	GENERATED_BODY()

public:
	// Guarded entry point — jump AND load in one call. Runs the
	// manager's jump gates (unknown anchor / no rig / blackout /
	// A5 lock / state gates), then the jump, then the map load.
	// Returns false when the jump is refused or the load is
	// refused; on a refusal nothing changes.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Level")
	bool LoadAnchorMap(FName AnchorId);

	// Load the anchor's map after a successful jump. Called by
	// the manager at the end of JumpToAnchor (when its
	// bLoadLevelOnJump flag is on) and by LoadAnchorMap (when
	// the flag is off). Does NOT re-run the jump gates — see the
	// header comment: the jump already succeeded and already
	// added +30 headache, so re-gating would refuse a jump that
	// landed at 100 as a blackout. Validates only that the
	// anchor exists and has a map name. Returns false on a
	// refusal; the jump itself is NOT undone by a load failure
	// (the player is in the anchor, just still standing in the
	// old level — the log says so).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Level")
	bool LoadMapForAnchor(FName AnchorId);

	// Jump back: load the map the player came from (the return
	// anchor recorded by LoadMapForAnchor, or the present map
	// when the player came from the present). A return is a
	// level load, not a jump — no headache, no gates (the
	// player already earned the return by jumping there), and
	// no travelled flag. Returns false when no return was
	// recorded. After a return, the anchor just left becomes
	// the new return anchor, so the player can jump back again.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Level")
	bool ReturnToPreviousAnchor();

	// Called by the game mode's BeginPlay in a freshly loaded
	// level: when the loaded map matches the pending load, the
	// load is finished — OnLevelLoadFinished fires and the
	// pending load clears. A non-matching map (a normal level
	// start, or a load that was never requested) does nothing.
	// The match uses EndsWith because PIE prefixes the map name.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Level")
	void NotifyLevelLoaded(FName MapName);

	// The anchor the player came from (NAME_None when the
	// present), or NAME_None when no return was recorded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Level")
	FName GetReturnAnchorId() const;

	// The map the return loads (the return anchor's MapName, or
	// the present map from the save's chapter entry), or
	// NAME_None when no return was recorded.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Level")
	FName GetReturnMapName() const;

	// The map a load is waiting on, or NAME_None when no load
	// is pending.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Level")
	FName GetPendingLoadMapName() const;

	// Clear the pending load without firing anything (e.g.
	// quit-to-menu mid-load). The return anchor is untouched.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Level")
	void ClearPendingLoad();

	// Fired before the level load starts.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Level")
	FOnLevelLoadStarted OnLevelLoadStarted;

	// Fired when the new level reports in.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Level")
	FOnLevelLoadFinished OnLevelLoadFinished;

private:
	// The manager that owns this loader (the outer, set by
	// CreateDefaultSubobject in the manager's constructor).
	ATimeTravelManager* GetManager() const;

	// The game mode's current save chapter, for the present map
	// (FEchoTimelineData chapter entry MapName). NAME_None when
	// there is no game mode or no save.
	FName GetPresentMapName() const;

	// Cross-level state, process-lifetime: a hard OpenLevel
	// destroys the manager and this loader with the old level,
	// so the pending load and the return anchor survive here
	// until the new level's manager reads them. A custom
	// GameInstance subclass is the proper long-term home.
	static FName PendingLoadMapName;
	static FName ReturnAnchorId;
	static FName ReturnMapName;
};
