// Chaos destruction for ECHO (Unreal 5.8).
//
// ECHO-CODE-18. The set-piece director broadcasts destruction
// events as hooks; until now there was nothing behind them but
// the level. This object is the destruction, owned by the
// director (the same CreateDefaultSubobject shape as the
// convoy chase, the level loader, and the tool effects): the
// director calls it from FireEvent's destruction branch, and
// it fractures the geometry collections the event names.
//
// How an event finds its geometry (in order):
//   1. DestructionCollections — a designer-assigned map from
//      the event's LABEL to its UGeometryCollectionComponent
//      (e.g. "the platform shreds" -> the StationPlatform
//      collection). Assigned on the set-piece director in the
//      editor, per label.
//   2. The tag fallback — every actor tagged
//      "Destruction_<PieceId>" (e.g. Destruction_severed_line)
//      has its geometry collections fractured. The level tags
//      the destructible props; no per-event setup needed.
//   3. Neither — the Python fallback (setpieces.py LAPTOP
//      STEPS: "the destruction needs Chaos destruction
//      geometry (or the paper-tear ripple material on the
//      props)"): OnDestructionFallback broadcasts with the
//      piece, label, and detail, and the level applies the
//      paper-tear ripple material to the prop (or hides it).
//      Nothing is destroyed by code in that case, and the
//      piece still plays — the destruction is a hook, not a
//      gate.
//
// (Code sprint 20, ECHO-CODE-20: the fallback is no longer
// entirely the level's job. For the labels in RippleLabels
// — the two paper-tear events, "paper tears around the ring"
// and "the tear reaches the station" — the destruction hook
// hands the prop tagged "Destruction_<PieceId>" to
// UEchoPaperTearRipple, which drives the ripple material on
// it (or hides it when no material is assigned). The
// OnDestructionFallback broadcast still fires, so a level
// that already acts on the hook keeps working. The other
// fallback labels are deliberately NOT rippled: "the escort
// flips" is the chase's Pit() (rippling the RamCar would hide
// the car the flip needs), and "the doors open" is the van
// doors sliding (the van must stay visible) — for those the
// broadcast is the whole fallback, as before. A designer
// adds a label to RippleLabels to ripple any other fallback
// event.)
//
// What this class owns:
//   - ApplyDestruction: fracture the collections for one
//     destruction event, returning how many were fractured
//     (0 = the fallback broadcast fired instead).
//   - FractureCollection: fracture one collection —
//     SetSimulatePhysics(true) so the pieces fall, then
//     CrumbleActiveClusters() so the clusters break apart.
//     A collection already fractured is a no-op (it is
//     remembered in FracturedCollections), so an event that
//     fires twice does not re-fracture it.
//   - the two delegates below, for the level to act on.
//
// What it deliberately does NOT own: the geometry-collection
// assets themselves (UGeometryCollectionComponent slots, null
// until assigned — the laptop builds them; a destruction event
// with no collection fires the fallback broadcast and the
// piece still plays), the paper-tear ripple material (the
// level applies it on the fallback broadcast), or the
// destruction's sound (a destruction event's detail is free
// text, not an SFX_EVENTS key — the audio director plays it
// only on an exact key match, like the set-piece sound
// events; 0 of the 13 sound events match, and the 9
// destruction details match none either).

#pragma once

#include "CoreMinimal.h"
#include "UObject/NoExportTypes.h"
#include "EchoDestruction.generated.h"

class UGeometryCollectionComponent;
class UEchoPaperTearRipple;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnDestructionFractured, FName, PieceId, FName, Label, int32, CollectionsFractured);
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnDestructionFallback, FName, PieceId, FName, Label, FString, Detail);

UCLASS(BlueprintType)
class ECHO_API UEchoDestruction : public UObject
{
	GENERATED_BODY()

public:
	UEchoDestruction();

	// Fracture the geometry for one destruction event: the
	// per-label collection first, then every collection on
	// every actor tagged "Destruction_<PieceId>". Returns how
	// many collections were fractured (0 when none was found
	// — the fallback broadcast fires instead, and the piece
	// still plays). A collection already fractured is not
	// fractured twice.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Destruction")
	int32 ApplyDestruction(FName PieceId, FName Label, const FString& Detail);

	// Fracture one geometry collection: simulate physics so
	// the pieces fall, then crumble the active clusters so
	// they break apart. Returns false when the collection is
	// null or already fractured (a no-op, never a crash).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Destruction")
	bool FractureCollection(UGeometryCollectionComponent* Collection);

	// Fired when a destruction event fractured at least one
	// collection: the piece, the event label, and how many
	// collections broke.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Destruction")
	FOnDestructionFractured OnDestructionFractured;

	// Fired when a destruction event found no geometry at all:
	// the piece, the event label, and the event's detail, so
	// the level can apply the paper-tear ripple material (or
	// hide the prop). The piece still plays.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Destruction")
	FOnDestructionFallback OnDestructionFallback;

	// The geometry collection for each destruction event, by
	// the event's LABEL (setpieces.py PIECES event labels,
	// e.g. "the platform shreds" -> the StationPlatform
	// collection, "the roof collapses" -> the station roof
	// collection). Assigned on the set-piece director in the
	// editor. Null until assigned — an event with no entry
	// here falls through to the tag lookup below.
	//
	// What the designer must build (on the set-piece director
	// Blueprint child, field Destruction ->
	// DestructionCollections): one UGeometryCollection asset
	// per destructible prop, placed in the level as a
	// GeometryCollectionActor / component, and named here by
	// the event label it breaks for. The 9 destruction
	// events in the Python directors:
	//   severed_line: "the tear reaches the station"
	//     (track tears, paper-tear ripple), "the platform
	//     shreds" (StationPlatform, 40 pieces), "the roof
	//     collapses" (station roof, dust, no fire),
	//     "the line is gone" (ElevatedTrack dissolves);
	//   chicago_raid: "the door comes down" (ChicagoFlatWall
	//     door panel, dust);
	//   convoy_ram: "the escort flips" (RamCar flips — the
	//     flip itself is the chase's Pit(), see
	//     EchoConvoyVehicles; a collection here would shatter
	//     the car instead, so leave this one unassigned
	//     unless the level wants both);
	//   lab_portal: "paper tears around the ring" (the air
	//     tears, RIPPLE_LOOK — a material, not a collection;
	//     leave unassigned and let the fallback broadcast
	//     carry it);
	//   bridge_van: "the doors open" (snow falls off the van
	//     doors as they slide open — the doors slide, they do
	//     not break; leave unassigned);
	//   campus_siege: "the door comes down" (lab door panel,
	//     glass, dust).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Destruction")
	TMap<FName, TObjectPtr<UGeometryCollectionComponent>> DestructionCollections;

	// The paper-tear ripple hook (code sprint 20,
	// ECHO-CODE-20), created in the constructor. It drives
	// the ripple material on the tagged prop when a
	// destruction event finds no geometry — for the labels
	// in RippleLabels only. Read it through
	// GetPaperTearRipple; the ripple material itself is
	// assigned on the hook (M_RippleTear, null until
	// assigned).
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Destruction")
	TObjectPtr<UEchoPaperTearRipple> PaperTearRipple = nullptr;

	// The paper-tear ripple hook, for Blueprint callers that
	// want to drive a ripple directly (or assign its
	// material).
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Destruction")
	UEchoPaperTearRipple* GetPaperTearRipple() const { return PaperTearRipple; }

	// The destruction event labels the paper-tear ripple
	// hook drives on the fallback path (code sprint 20).
	// The two paper-tear events in the Python directors:
	//   "paper tears around the ring" (lab_portal — the air
	//     tears, RIPPLE_LOOK, a material, not a collection);
	//   "the tear reaches the station" (severed_line — the
	//     track tears ahead of the platform, paper-tear
	//     ripple).
	// Any other label that falls back ("the escort flips",
	// "the doors open") is left to its own hook (the chase's
	// Pit(), the sliding van doors) and the broadcast —
	// rippling the RamCar or the van would hide the prop the
	// piece needs. A designer adds a label here to ripple
	// any other fallback event.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Destruction")
	TArray<FName> RippleLabels = {
		FName(TEXT("paper tears around the ring")),
		FName(TEXT("the tear reaches the station"))
	};

private:
	// The first actor tagged "Destruction_<PieceId>", or
	// nullptr when no prop carries the tag. The ripple hook
	// drives this prop on the fallback path.
	AActor* FindRippleProp(FName PieceId);

	// Collections already fractured this run. A second event
	// for the same collection (a piece replayed, or two
	// labels naming the same prop) does not re-fracture it.
	UPROPERTY()
	TArray<TObjectPtr<UGeometryCollectionComponent>> FracturedCollections;
};
