"""Generate the C++ patrol data table from the Python directors.

    python3 Kit/tools/gen_patrol_data.py

The Python directors are the source of truth for patrols
(patrols.py PATROLS, plus the deepen3 / deepen4 register() calls
that add the trial-map routes at import — 85 bare, 98 registered).
This script mirrors them into
Source/ECHO/Public/EchoPatrolData.h and
Source/ECHO/Private/EchoPatrolData.cpp, so the C++ patrol
component (code sprint 3) reads the same 98 routes the offline
validators check — no hand transcription, no drift.

The generated files use plain member assignment (not aggregate
initialisation) so they do not depend on USTRUCT aggregate rules.
Re-run after any patrol director change and re-run
cpp_validate.py; the validator counts the generated entries
(98 routes) and checks every route id against the Python table.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(REPO, "Content", "Python")
sys.path.insert(0, KIT)

from echo_kit import patrols as PT
from echo_kit import deepen3 as D3
from echo_kit import deepen4 as D4

MODE_MAP = {
    "loop": "EEchoPatrolMode::Loop",
    "pingpong": "EEchoPatrolMode::PingPong",
    "once": "EEchoPatrolMode::Once",
}


def main():
    # deepen3 / deepen4 register() add the trial-map routes into
    # patrols.PATROLS at import, exactly as the game does.
    D3.register()
    D4.register()
    routes = PT.PATROLS
    assert len(routes) == 98, \
        "expected 98 patrol routes, found %d" % len(routes)
    for route_id, spec in routes.items():
        assert spec["mode"] in MODE_MAP, \
            "route %s has unknown mode %r" % (route_id, spec["mode"])
        assert len(spec["waypoints"]) >= 2, \
            "route %s has fewer than 2 waypoints" % route_id

    header = """// Patrol data for ECHO (Unreal 5.8).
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
\t// Route id, e.g. "hub_wall_patrol".
\tFName RouteId;

\t// Waypoints in map space (x, y, z), in walk order. The Python
\t// routes reuse trigger centres, so patrols and beats cannot
\t// drift apart.
\tTArray<FVector> Waypoints;

\tEEchoPatrolMode Mode = EEchoPatrolMode::Loop;

\t// Walk speed in cm/s (Python routes: 60..150).
\tfloat Speed = 100.0f;

\t// Seconds to pause at each waypoint.
\tfloat PauseSeconds = 2.0f;
};

// Static access to the generated patrol table.
struct FEchoPatrolData
{
\t// All 98 patrol routes, keyed by route id.
\tstatic const TMap<FName, FEchoPatrolRoute>& GetPatrolRoutes();

\t// One patrol route, or nullptr when the id is unknown.
\tstatic const FEchoPatrolRoute* FindPatrolRoute(FName RouteId);

private:
\t// Builder for the table above (plain member assignment).
\tstatic TMap<FName, FEchoPatrolRoute> BuildPatrolRoutes();
};
"""

    lines = []
    lines.append("// Patrol data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_patrol_data.py")
    lines.append("// Mirrors the Python directors: %d patrol routes"
                 % len(routes))
    lines.append("// (patrols.py PATROLS + deepen3 / deepen4 register()).")
    lines.append("")
    lines.append('#include "EchoPatrolData.h"')
    lines.append("")
    lines.append("const TMap<FName, FEchoPatrolRoute>& FEchoPatrolData::GetPatrolRoutes()")
    lines.append("{")
    lines.append("\tstatic TMap<FName, FEchoPatrolRoute> Routes = BuildPatrolRoutes();")
    lines.append("\treturn Routes;")
    lines.append("}")
    lines.append("")
    lines.append("const FEchoPatrolRoute* FEchoPatrolData::FindPatrolRoute(FName RouteId)")
    lines.append("{")
    lines.append("\treturn GetPatrolRoutes().Find(RouteId);")
    lines.append("}")
    lines.append("")
    lines.append("TMap<FName, FEchoPatrolRoute> FEchoPatrolData::BuildPatrolRoutes()")
    lines.append("{")
    lines.append("\tTMap<FName, FEchoPatrolRoute> Routes;")
    for route_id in sorted(routes):
        spec = routes[route_id]
        lines.append("\t{")
        lines.append("\t\tFEchoPatrolRoute Route;")
        lines.append('\t\tRoute.RouteId = FName(TEXT("%s"));' % route_id)
        for x, y, z in spec["waypoints"]:
            lines.append("\t\tRoute.Waypoints.Add(FVector(%.1ff, %.1ff, %.1ff));"
                         % (float(x), float(y), float(z)))
        lines.append("\t\tRoute.Mode = %s;" % MODE_MAP[spec["mode"]])
        lines.append("\t\tRoute.Speed = %.1ff;" % float(spec["speed"]))
        lines.append("\t\tRoute.PauseSeconds = %.1ff;" % float(spec["pause"]))
        lines.append("\t\tRoutes.Add(Route.RouteId, Route);")
        lines.append("\t}")
    lines.append("\treturn Routes;")
    lines.append("}")

    header_path = os.path.join(REPO, "Source", "ECHO", "Public", "EchoPatrolData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private", "EchoPatrolData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(header)
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("gen_patrol_data: wrote %s and %s (%d routes)"
          % (header_path, source_path, len(routes)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
