// Patrol data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_patrol_data.py
// The Python directors are the source of truth (patrols.py PATROLS
// plus the deepen3 / deepen4 register() calls — 85 bare, 98
// registered). This file mirrors all 98 routes, so the C++ patrol
// component (code sprint 3) reads the same routes the offline
// validators check. Plain member assignment is used throughout,
// not aggregate initialisation, so nothing here depends on USTRUCT
// aggregate rules.

#pragma once

#include "CoreMinimal.h"
#include "EchoCombatTypes.h"

// One patrol route (patrols.py PATROLS entry). A plain struct, not
// a USTRUCT: the patrol component exposes the route's fields as
// its own properties and takes the route by const reference.
struct FEchoPatrolRoute
{
	// Route id, e.g. "hub_wall_patrol".
	FName RouteId;

	// Waypoints in map space (x, y, z), in walk order. The Python
	// routes reuse trigger centres, so patrols and beats cannot
	// drift apart.
	TArray<FVector> Waypoints;

	EEchoPatrolMode Mode = EEchoPatrolMode::Loop;

	// Walk speed in cm/s (Python routes: 60..150).
	float Speed = 100.0f;

	// Seconds to pause at each waypoint.
	float PauseSeconds = 2.0f;
};

// Static access to the generated patrol table.
struct FEchoPatrolData
{
	// All 98 patrol routes, keyed by route id.
	static const TMap<FName, FEchoPatrolRoute>& GetPatrolRoutes();

	// One patrol route, or nullptr when the id is unknown.
	static const FEchoPatrolRoute* FindPatrolRoute(FName RouteId);

private:
	// Builder for the table above (plain member assignment).
	static TMap<FName, FEchoPatrolRoute> BuildPatrolRoutes();
};
