"""
Configuration loader supporting TOML file parsing and CLI flag overrides.
"""

import os
from pathlib import Path
from typing import Any, Dict, Optional

try:
    import tomllib  # Python 3.11+ built-in
except ImportError:
    try:
        import tomli as tomllib  # Fallback for Python 3.10
    except ImportError:
        tomllib = None

from brave_trace.config.settings import Settings, default_settings
from brave_trace.logging.logger import logger


def load_config_file(filepath: Optional[str] = None) -> Dict[str, Any]:
    """
    Search for and load TOML configuration file.

    Lookup locations:
        1. Explicit filepath (if provided)
        2. `./config.toml` (Current Working Directory)
        3. `~/.config/brave-trace/config.toml` (User Home)

    Returns:
        Dictionary of loaded configuration settings.
    """
    if not tomllib:
        logger.debug("TOML parser not available. Using default settings.")
        return {}

    candidate_paths = []
    if filepath:
        candidate_paths.append(Path(filepath))
    candidate_paths.append(Path.cwd() / "config.toml")
    candidate_paths.append(Path.home() / ".config" / "brave-trace" / "config.toml")

    for path in candidate_paths:
        if path.is_file():
            try:
                with open(path, "rb") as f:
                    data = tomllib.load(f)
                    logger.debug(f"Loaded configuration from {path}")
                    return data
            except Exception as e:
                logger.warning(f"Failed to parse TOML config at {path}: {e}")

    return {}


def apply_config(settings_obj: Settings, config_dict: Dict[str, Any]) -> None:
    """Apply dict settings onto Settings dataclass instance."""
    if "workers" in config_dict:
        settings_obj.MAX_WORKER_THREADS = int(config_dict["workers"])
    if "timeout" in config_dict:
        settings_obj.DEFAULT_TIMEOUT_MS = int(config_dict["timeout"]) * 1000
    if "max_hops" in config_dict:
        settings_obj.DEFAULT_MAX_HOPS = int(config_dict["max_hops"])

    # Nested table parsing
    if "dns" in config_dict and isinstance(config_dict["dns"], dict):
        dns_cfg = config_dict["dns"]
        if "timeout" in dns_cfg:
            settings_obj.DNS_TIMEOUT_SEC = float(dns_cfg["timeout"])

    if "geo" in config_dict and isinstance(config_dict["geo"], dict):
        geo_cfg = config_dict["geo"]
        if "primary_url" in geo_cfg:
            settings_obj.GEO_IP_PRIMARY_URL = str(geo_cfg["primary_url"])

    if "ui" in config_dict and isinstance(config_dict["ui"], dict):
        ui_cfg = config_dict["ui"]
        if "theme" in ui_cfg:
            settings_obj.UI_THEME = str(ui_cfg["theme"])
