"""Generate the C++ staged-map table from the live C++ data tables.

    python3 Kit/tools/gen_staging_data.py

ECHO_STAGES — the staged-build configuration (code sprint 45,
ECHO-CODE-45). The source of truth is the map names the C++ data
tables already carry: every ``"L_..."`` level name in the generated
data tables (anchors, chapter map, historic / trials / hub /
campaign / intro / epilogue chapters and their return maps,
cinematics, encounters, set pieces, collectibles). This script
parses those tables, takes the union, and mirrors it into
Source/ECHO/Public/EchoStagingData.h and
Source/ECHO/Private/EchoStagingData.cpp, so the C++ staging check
(UEchoStagingCheck) and the packaging config (Config/DefaultGame.ini
MapsToCook, Kit/BuildStaged.bat -map list) all read the same list
the game itself references — no hand transcription, no drift.

The staged list is 65 maps today (re-measured on every run; the
count is printed, not asserted — a new map added to any data table
legitimately grows the list, and cpp_validate.py pins the count).
The order is fixed: prologue / intro, trials, Josh hub maps, Miami,
Rivers' office, the Lakemont hub, the Ripple demo map, anchor maps,
historic maps; alphabetical inside each group. A map whose name
matches no known prefix lands in a last group and is reported, so
a new map family does not silently sort to the end unnoticed.

Per-map provenance is recorded as a comma-separated source tag
(anchor, chapter, historic, trials, hub, campaign, intro,
epilogue, cinematic, encounter, setpiece, collectible,
anchor-chapter, anchor-return), so the doc
(Docs/cpp-packaging-stages.md) can say where each name comes from.

Names this script deliberately does NOT stage (Python-only aliases,
not levels — see Docs/cpp-packaging-stages.md §7):
  L_Historic_Saqqara  (graphics_detail.py dust key; the map is
                       L_Historic_Egypt2650)
  L_Hub               (quest_runtime.py MAP_KEY; the map is
                       L_Hub_Lakemont)
  L_Trial1            (trial1_runtime.py MAP_KEY; the map is
                       L_Trial1_Riverside2008)
  L_Trial2_1978 / L_Trial3_1990s / L_Trial4_1960s / L_Trial5_1980s /
  L_Trial6_1990s      (editor_tools.py shorthand; the maps are
                       L_Trial2_Riverside1978, L_Trial3_Midtown1990s,
                       L_Trial4_Elevated1960s, L_Trial5_Courthouse1980s,
                       L_Trial6_Family1990s)

Re-run after any data-table change and re-run cpp_validate.py; the
validator re-derives the same union independently and checks the
generated table, DefaultGame.ini MapsToCook, and BuildStaged.bat
against it field for field.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

# C++ data-table file -> source tag for every map name found in it.
# These are the tables the game reads: the level loader opens anchor
# MapNames and chapter MapNames (plus return maps), and the
# directors / journals / encounters / set pieces / cinematics /
# collectibles play on the rest. A map referenced by any of them
# must be cooked, or the packaged build cannot reach that content.
DATA_FILES = (
    ("Source/ECHO/Private/EchoAnchorData.cpp", "anchor"),
    ("Source/ECHO/Private/EchoTimelineTypes.cpp", "chapter"),
    ("Source/ECHO/Private/EchoHistoricData.cpp", "historic"),
    ("Source/ECHO/Private/EchoAnchorChapterData.cpp", "anchor-chapter"),
    ("Source/ECHO/Private/EchoAnchorDirector.cpp", "anchor-return"),
    ("Source/ECHO/Private/EchoTrialsData.cpp", "trials"),
    ("Source/ECHO/Private/EchoHubData.cpp", "hub"),
    ("Source/ECHO/Private/EchoCampaignData.cpp", "campaign"),
    ("Source/ECHO/Private/EchoIntroData.cpp", "intro"),
    ("Source/ECHO/Private/EchoEpilogueData.cpp", "epilogue"),
    ("Source/ECHO/Private/EchoCinematicData.cpp", "cinematic"),
    ("Source/ECHO/Private/EchoEncounterData.cpp", "encounter"),
    ("Source/ECHO/Private/EchoSetPieceData.cpp", "setpiece"),
    ("Source/ECHO/Private/EchoCollectiblesData.cpp", "collectible"),
)

MAP_RE = re.compile(r'"(L_[A-Za-z0-9_]+)"')

# (prefix, group) in staged order. A name matching no prefix below
# falls into group 99 and is reported by main().
GROUPS = (
    ("L_Prologue_Gala", 0),
    ("L_Intro_", 1),
    ("L_Trial", 2),
    ("L_Josh_", 3),
    ("L_Miami1989", 4),
    ("L_Rivers_Office", 5),
    ("L_Hub_Lakemont", 6),
    ("L_Riverside_Ripple", 7),
    ("L_Anchor_", 8),
    ("L_Historic_", 9),
)


def group_of(name):
    for prefix, group in GROUPS:
        if name.startswith(prefix):
            return group
    return 99


def collect_maps():
    """Map name -> sorted list of source tags, from the data tables."""
    found = {}
    for rel_path, tag in DATA_FILES:
        path = os.path.join(REPO, rel_path)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        for name in MAP_RE.findall(text):
            found.setdefault(name, set()).add(tag)
    return {name: sorted(tags) for name, tags in found.items()}


def staged_order(maps):
    """Staged order: group rank, then alphabetical inside the group."""
    return sorted(maps, key=lambda n: (group_of(n), n))


def render_header(maps):
    lines = []
    lines.append("// Staging data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_staging_data.py")
    lines.append("// The C++ data tables are the source of truth (every")
    lines.append("// \"L_...\" level name in the anchor table, the chapter")
    lines.append("// map, the historic / trials / hub / campaign / intro /")
    lines.append("// epilogue tables and their return maps, the cinematic,")
    lines.append("// encounter, set-piece, and collectible tables — %d maps"
                 % len(maps))
    lines.append("// today). This file mirrors that union, so the C++")
    lines.append("// staging check (UEchoStagingCheck) and the packaging")
    lines.append("// config (Config/DefaultGame.ini MapsToCook,")
    lines.append("// Kit/BuildStaged.bat) all read the same list the game")
    lines.append("// itself references. Plain structs, not USTRUCTs: the")
    lines.append("// staging check exposes its own report struct.")
    lines.append("//")
    lines.append("// Order is fixed: prologue / intro, trials, Josh hub")
    lines.append("// maps, Miami, Rivers' office, the Lakemont hub, the")
    lines.append("// Ripple demo map, anchor maps, historic maps;")
    lines.append("// alphabetical inside each group.")
    lines.append("")
    lines.append("#pragma once")
    lines.append("")
    lines.append('#include "CoreMinimal.h"')
    lines.append("")
    lines.append("// One staged map: its level name and the data tables")
    lines.append("// that reference it (comma-separated source tags, e.g.")
    lines.append('// "anchor,chapter" — see Docs/cpp-packaging-stages.md')
    lines.append("// §2 for what each tag means).")
    lines.append("struct FEchoStagedMap")
    lines.append("{")
    lines.append("\t// Level asset name, e.g. L_Prologue_Gala.")
    lines.append("\tFName MapName;")
    lines.append("")
    lines.append("\t// Source tables that reference this map, e.g.")
    lines.append('\t// "anchor,chapter". Empty only when the map is')
    lines.append("\t// staged but unreferenced — which the validator")
    lines.append("\t// forbids, so this never happens in practice.")
    lines.append("\tFString Sources;")
    lines.append("};")
    lines.append("")
    lines.append("// Static access to the generated staged-map table.")
    lines.append("struct FEchoStagingData")
    lines.append("{")
    lines.append("\t// All staged maps, in staged order (prologue /")
    lines.append("\t// intro first, historic last).")
    lines.append("\tstatic const TArray<FEchoStagedMap>& GetStagedMaps();")
    lines.append("")
    lines.append("\t// Number of staged maps (65 today).")
    lines.append("\tstatic int32 GetStagedMapCount();")
    lines.append("")
    lines.append("\t// True when the map is in the staged list.")
    lines.append("\tstatic bool IsStagedMap(FName MapName);")
    lines.append("")
    lines.append("\t// The source tags for a staged map, or an empty")
    lines.append("\t// string when the map is not staged.")
    lines.append("\tstatic FString GetStagedMapSources(FName MapName);")
    lines.append("")
    lines.append("private:")
    lines.append("\t// Builder for the table above (plain member")
    lines.append("\t// assignment).")
    lines.append("\tstatic TArray<FEchoStagedMap> BuildStagedMaps();")
    lines.append("};")
    lines.append("")
    return "\n".join(lines)


def render_source(maps, provenance):
    lines = []
    lines.append("// Staging data for ECHO (Unreal 5.8).")
    lines.append("//")
    lines.append("// GENERATED FILE — do not hand-edit. Regenerate with:")
    lines.append("//   python3 Kit/tools/gen_staging_data.py")
    lines.append("// See the header for the source of truth and the")
    lines.append("// staged order.")
    lines.append("")
    lines.append('#include "EchoStagingData.h"')
    lines.append("")
    lines.append("const TArray<FEchoStagedMap>& FEchoStagingData::GetStagedMaps()")
    lines.append("{")
    lines.append("\tstatic TArray<FEchoStagedMap> Staged = BuildStagedMaps();")
    lines.append("\treturn Staged;")
    lines.append("}")
    lines.append("")
    lines.append("int32 FEchoStagingData::GetStagedMapCount()")
    lines.append("{")
    lines.append("\treturn GetStagedMaps().Num();")
    lines.append("}")
    lines.append("")
    lines.append("bool FEchoStagingData::IsStagedMap(FName MapName)")
    lines.append("{")
    lines.append("\tfor (const FEchoStagedMap& Entry : GetStagedMaps())")
    lines.append("\t{")
    lines.append("\t\tif (Entry.MapName == MapName)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn true;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("\treturn false;")
    lines.append("}")
    lines.append("")
    lines.append("FString FEchoStagingData::GetStagedMapSources(FName MapName)")
    lines.append("{")
    lines.append("\tfor (const FEchoStagedMap& Entry : GetStagedMaps())")
    lines.append("\t{")
    lines.append("\t\tif (Entry.MapName == MapName)")
    lines.append("\t\t{")
    lines.append("\t\t\treturn Entry.Sources;")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append('\treturn FString();')
    lines.append("}")
    lines.append("")
    lines.append("TArray<FEchoStagedMap> FEchoStagingData::BuildStagedMaps()")
    lines.append("{")
    lines.append("\tTArray<FEchoStagedMap> Staged;")
    for name in maps:
        sources = ",".join(provenance[name])
        lines.append("\t{")
        lines.append("\t\tFEchoStagedMap Entry;")
        lines.append('\t\tEntry.MapName = FName(TEXT("%s"));' % name)
        lines.append('\t\tEntry.Sources = FString(TEXT("%s"));' % sources)
        lines.append("\t\tStaged.Add(Entry);")
        lines.append("\t}")
    lines.append("\treturn Staged;")
    lines.append("}")
    lines.append("")
    return "\n".join(lines)


def main():
    provenance = collect_maps()
    maps = staged_order(provenance)
    unknown = [name for name in maps if group_of(name) == 99]
    for name in unknown:
        print("WARNING: %s matches no known map group (staged last) — "
              "add a group in gen_staging_data.py" % name)
    header_path = os.path.join(REPO, "Source", "ECHO", "Public",
                               "EchoStagingData.h")
    source_path = os.path.join(REPO, "Source", "ECHO", "Private",
                               "EchoStagingData.cpp")
    with open(header_path, "w", encoding="utf-8") as fh:
        fh.write(render_header(maps))
    with open(source_path, "w", encoding="utf-8") as fh:
        fh.write(render_source(maps, provenance))
    print("gen_staging_data: %d staged maps -> %s, %s"
          % (len(maps), header_path, source_path))
    print("MapsToCook lines for Config/DefaultGame.ini:")
    for name in maps:
        print('+MapsToCook=(FilePath="/Game/ECHO/Maps/%s")' % name)
    print("RunUAT -map argument:")
    print("+".join(maps))
    print("Markdown provenance table for Docs/cpp-packaging-stages.md:")
    for name in maps:
        print("| `%s` | %s |" % (name, ", ".join(provenance[name])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
