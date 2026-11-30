# DARK SOULS: REMASTERED (v1.1.9) — Portable Workspace Helper (build 450186c9)
import json
import os
import platform

APP_METADATA = {
    "name": "DARK SOULS: REMASTERED",
    "version": "v1.1.9",
    "build_id": "450186c9",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
