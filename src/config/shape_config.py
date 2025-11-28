"""
Helpers to load shape configuration overrides from disk.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None

DEFAULT_CONFIG_PATHS = (
    Path(os.environ.get("SHAPE_CONFIG_PATH", "")),
    Path("config/shapes.yaml"),
    Path("config/shapes.json"),
)


def _read_yaml(path: Path) -> dict[str, Any]:
    if not yaml:
        raise RuntimeError("PyYAML not installed, unable to read YAML file")
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def _read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def load_shape_overrides(config_path: str | Path | None = None) -> dict[str, Any]:
    """
    Load custom stage definitions for load-test shapes.

    Parameters
    ----------
    config_path : str | Path | None
        Optional explicit path to the config file. If omitted, a list of
        default locations (env + config directory) is checked.

    Returns
    -------
    dict[str, Any]
        Mapping keyed by shape identifier (``"rampup"``, ``"plateau"``, ecc.)
        containing stage lists compatible con le classi shape. In case no file
        is found, an empty dictionary is returned.
    """
    paths: tuple[Path, ...]
    if config_path:
        paths = (Path(config_path),)
    else:
        paths = DEFAULT_CONFIG_PATHS

    for path in paths:
        if not path:
            continue
        if not path.exists():
            continue
        suffix = path.suffix.lower()
        if suffix in {".yaml", ".yml"}:
            return _read_yaml(path)
        if suffix == ".json":
            return _read_json(path)
    return {}

