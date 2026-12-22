"""Asset lookups that work while the game is playing.

`unreal.EditorAssetLibrary` refuses every call during Play-In-Editor ("The Editor is currently in a play
mode") and returns False / None, so anything a director loads mid-game has to go through the asset registry
and `unreal.load_asset` instead.
"""
import unreal


def _registry():
    return unreal.AssetRegistryHelpers.get_asset_registry()


def _package(path):
    return str(path).split(".")[0]


def exists(path):
    return bool(_registry().get_assets_by_package_name(unreal.Name(_package(path))))


def load(path):
    """The asset at `path`, or None."""
    return unreal.load_asset(_package(path)) if exists(path) else None


def has_folder(folder):
    return bool(_registry().get_assets_by_path(unreal.Name(folder), recursive=True))


def assets_in(folder, cls_name):
    """The assets of class `cls_name` directly inside `folder`, in name order."""
    found = _registry().get_assets_by_path(unreal.Name(folder), recursive=False) or []
    out = []
    for package in sorted(str(d.package_name) for d in found):
        asset = unreal.load_asset(package)
        if asset is not None and str(asset.get_class().get_name()) == cls_name:
            out.append(asset)
    return out
