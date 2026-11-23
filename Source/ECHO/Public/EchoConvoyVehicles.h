// Convoy vehicles for ECHO (Unreal 5.8).
//
// ECHO-CODE-18. The convoy chase state machine (UEchoConvoyChase,
// code sprint 10) has driven the route, the speed, the rams, the
// PITs, and Rivers' vision as pure numbers — until now there
// were no actors to drive. These are the actors: the convoy car
// (BP_Convoy — the ambulance — and BP_RamCar — the German escort
// car) and the helicopter (the cover overhead in ch. 10).
// The chase drives them when the level assigns them through
// UEchoConvoyChase::SetVehicles; with none assigned the chase
// works exactly as before (a walk objective in PIE), because
// the vehicles are the picture, not the state machine.
//
// What each actor owns:
//   - AEchoConvoyCar: a mesh slot (null until assigned), a speed
//     and a route direction, driving along the route in Tick,
//     Ram() (a ram hit drops the speed 300, the chase's number),
//     and Pit() (the car flips — the mesh rolls 180 degrees and
//     the car stops — and broadcasts, for the slow-mo flip).
//   - AEchoHelicopter: a mesh slot, a rotor mesh slot spun in
//     Tick, and MoveTo / HoverAt — it flies ahead of the convoy
//     on the chase's Heli() call and hovers there.
//   - Both actors are best-effort, like the tool visuals: a car
//     with no mesh still drives (invisible), a helicopter with
//     no mesh still flies, and the log says the mesh is missing
//     once — the chase never waits on an asset.
//
// What they deliberately do NOT own: the meshes themselves
// (UStaticMesh slots, null until assigned — the laptop builds
// BP_Convoy / BP_RamCar / the helicopter mesh + rotor; see the
// doc), the chase state (the chase owns the route, the speed,
// the phase, and Rivers' vision — the actors only move where
// it tells them), or the rotor wash (the helicopter_rotor SFX
// event plays through the audio director; the rotor Niagara
// the Python directors name is still a laptop step).
// (Code sprint 20, ECHO-CODE-20: the rotor Niagara line above
// is out of date — the hook is now C++ (AEchoHelicopter's
// RotorNiagaraSystem slot, driven with the rotor speed); only
// the NS_RotorWash asset is still the laptop step. See
// Docs/cpp-mix-ripple-rotor.md.)

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "EchoConvoyVehicles.generated.h"

class UNiagaraComponent;
class UNiagaraSystem;
class UStaticMesh;
class UStaticMeshComponent;

DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnConvoyCarRamHit);
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnConvoyCarPitted);
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnHelicopterArrived);

// One convoy car: the ambulance (BP_Convoy) or the German escort
// car (BP_RamCar). The chase drives it — SetSpeed /
// SetRouteDirection / StartDriving from Advance, Ram() from
// Ram, Pit() from Pit. With no mesh assigned it still drives,
// invisibly, and the log says so once.
UCLASS()
class ECHO_API AEchoConvoyCar : public AActor
{
	GENERATED_BODY()

public:
	AEchoConvoyCar();

	virtual void Tick(float DeltaTime) override;

	// Drive along RouteDirection at Speed (cm/s). A no-op
	// when the car is flipped (Pit stops it for good).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void StartDriving();

	// Stop driving. The car stays where it is.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void StopDriving();

	// The car's speed in cm/s. The chase sets this from its
	// own Speed (1500, never below 600) on Advance.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void SetSpeed(float NewSpeed);

	// The route direction (the convoy road runs west to east,
	// +X). The chase sets this from the route; the default is
	// +X.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void SetRouteDirection(FVector NewDirection);

	// A ram hit on this car: speed drops 300 (never below 0),
	// and OnRamHit broadcasts (the slow-mo flip shot listens
	// here). The chase's Ram() already dropped the chase
	// speed by the same 300 — this is the car showing it.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void Ram();

	// PIT the car: it flips — the mesh rolls 180 degrees and
	// the car stops driving — and OnPitted broadcasts. The
	// chase's Pit() already set the phase; this is the car
	// showing it. A car already flipped does not flip twice.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void Pit();

	// The car's speed in cm/s, or 0 when stopped.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Convoy")
	float GetSpeed() const { return Speed; }

	// True while the car is driving.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Convoy")
	bool IsDriving() const { return bDriving; }

	// True once the car has been PIT-flipped.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Convoy")
	bool IsFlipped() const { return bFlipped; }

	// Fired when this car takes a ram hit.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Convoy")
	FOnConvoyCarRamHit OnRamHit;

	// Fired when this car is PIT-flipped.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Convoy")
	FOnConvoyCarPitted OnPitted;

	// The car's mesh, assigned in the editor. Null until
	// assigned — the car still drives, invisibly, and the log
	// says so once in BeginPlay.
	//
	// What the designer must build (on the BP_Convoy /
	// BP_RamCar Blueprint child, field MeshAsset):
	//   BP_Convoy — the ambulance mesh (the chase's lead
	//     vehicle, ch. 10, Rivers in the back);
	//   BP_RamCar — the German escort car mesh (the car that
	//     rams the ambulance at J10.2 and flips on the PIT
	//     at J10.4).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Convoy")
	TObjectPtr<UStaticMesh> MeshAsset = nullptr;

	// The mesh component the asset is set on. Assigned in the
	// editor through MeshAsset, not directly.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Convoy")
	TObjectPtr<UStaticMeshComponent> Mesh = nullptr;

protected:
	virtual void BeginPlay() override;

private:
	// Speed in cm/s (the chase's speed, 1500 down to a 600
	// floor; a ram drops it 300).
	float Speed = 1500.0f;

	// The route direction, normalised. The convoy road runs
	// west to east (+X).
	FVector RouteDirection = FVector(1.0f, 0.0f, 0.0f);

	// True while driving; false when stopped or flipped.
	bool bDriving = false;

	// True once PIT-flipped. A flipped car never drives again.
	bool bFlipped = false;
};

// The helicopter covering the convoy (ch. 10, J10.7): rotor
// wash over the gates. The chase flies it ahead of the convoy
// on Heli(). With no mesh assigned it still flies, invisibly,
// and the log says so once.
UCLASS()
class ECHO_API AEchoHelicopter : public AActor
{
	GENERATED_BODY()

public:
	AEchoHelicopter();

	virtual void Tick(float DeltaTime) override;

	// Spin the rotor. A no-op when already spinning.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void StartRotor();

	// Stop the rotor.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void StopRotor();

	// The rotor speed in degrees per second (a design value —
	// the Python directors give no number). The default is
	// 1440 deg/s (4 rev/s, a fast idle); tune in the editor.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void SetRotorSpeed(float NewSpeed);

	// Fly to a location at Speed cm/s (default 1500, the
	// convoy speed). OnArrived broadcasts on arrival. The
	// rotor starts with the flight when it is not already
	// spinning.
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void MoveTo(FVector Target, float Speed = 1500.0f);

	// Hover at a location: fly there and stay. The chase calls
	// this with the point ahead of the convoy on Heli().
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void HoverAt(FVector Target);

	// Stop moving. The helicopter stays where it is (and keeps
	// hovering — the rotor keeps spinning).
	UFUNCTION(BlueprintCallable, Category = "ECHO|Convoy")
	void StopMoving();

	// True while the rotor is spinning.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Convoy")
	bool IsRotorSpinning() const { return bRotorSpinning; }

	// True while flying to a target.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Convoy")
	bool IsMoving() const { return bMoving; }

	// Fired on arrival at a MoveTo / HoverAt target.
	UPROPERTY(BlueprintAssignable, Category = "ECHO|Convoy")
	FOnHelicopterArrived OnArrived;

	// The helicopter's mesh, assigned in the editor. Null
	// until assigned — the helicopter still flies, invisibly,
	// and the log says so once in BeginPlay.
	//
	// What the designer must build (on the helicopter
	// Blueprint child, fields MeshAsset / RotorMeshAsset):
	//   the helicopter mesh (the body, skids, tail) and the
	//   rotor mesh (the main rotor blades, spun by the
	//   RotorMesh component in Tick).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Convoy")
	TObjectPtr<UStaticMesh> MeshAsset = nullptr;

	// The rotor mesh, assigned in the editor. Null until
	// assigned — the helicopter still flies, the rotor just
	// does not show.
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Convoy")
	TObjectPtr<UStaticMesh> RotorMeshAsset = nullptr;

	// The body mesh component. Assigned in the editor through
	// MeshAsset, not directly.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Convoy")
	TObjectPtr<UStaticMeshComponent> Mesh = nullptr;

	// The rotor mesh component, spun in Tick. Assigned in the
	// editor through RotorMeshAsset, not directly.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Convoy")
	TObjectPtr<UStaticMeshComponent> RotorMesh = nullptr;

	// The rotor wash / dust Niagara system (code sprint 20,
	// ECHO-CODE-20), assigned in the editor. Null until
	// assigned — with no system the helicopter still flies
	// and the rotor still spins in code (the spin is the
	// fallback); the wash is simply absent, and the log says
	// so once in BeginPlay.
	//
	// What the designer must build (on the helicopter
	// Blueprint child, field RotorNiagaraSystem):
	//   NS_RotorWash — a Niagara system for the rotor wash /
	//   dust kicked up under the helicopter, with a float
	//   user parameter named "RotorSpeed" (degrees per
	//   second, driven live from the rotor speed, so the
	//   wash strengthens as the rotor spins up).
	UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "ECHO|Convoy")
	TObjectPtr<UNiagaraSystem> RotorNiagaraSystem = nullptr;

	// The spawned rotor-wash component, or nullptr when no
	// system is assigned (or the spawn failed). Spawned in
	// BeginPlay, attached to the root; activated while the
	// rotor spins, deactivated when it stops.
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "ECHO|Convoy")
	TObjectPtr<UNiagaraComponent> RotorNiagara = nullptr;

	// True when a rotor-wash Niagara system is assigned.
	UFUNCTION(BlueprintCallable, BlueprintPure, Category = "ECHO|Convoy")
	bool HasRotorNiagara() const { return RotorNiagaraSystem != nullptr; }

protected:
	virtual void BeginPlay() override;

private:
	// Spawn the rotor-wash Niagara component when a system is
	// assigned (BeginPlay). A no-op when none is assigned.
	void SpawnRotorNiagara();

	// Drive the rotor-wash component from the rotor state:
	// activate it and set its "RotorSpeed" parameter while
	// the rotor spins, deactivate it when the rotor stops.
	// A no-op when no component spawned.
	void UpdateRotorNiagara();

private:
	// Rotor speed in degrees per second (a design value).
	float RotorSpeed = 1440.0f;

	// True while the rotor is spinning.
	bool bRotorSpinning = false;

	// The flight target, and whether the helicopter is flying
	// to it. Arrival is within 10 cm (a design value — the
	// helicopter never orbits the point).
	FVector MoveTarget = FVector::ZeroVector;
	bool bMoving = false;

	// Flight speed in cm/s.
	float MoveSpeed = 1500.0f;
};
