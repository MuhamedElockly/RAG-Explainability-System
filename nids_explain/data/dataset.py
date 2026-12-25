"""Dataset path resolution."""

import os
from pathlib import Path

from nids_explain.config import _PROJECT_ROOT, DEFAULT_DATASET_REL


def resolve_dataset_path():
    env_path = os.getenv("DATASET_CSV")
    candidates = [
        env_path,
        str(_PROJECT_ROOT / DEFAULT_DATASET_REL),
        str(Path.cwd() / DEFAULT_DATASET_REL),
    ]
    for path in candidates:
        if path and Path(path).exists():
            return path
    raise FileNotFoundError(
        "Dataset CSV not found. Set DATASET_CSV env var or place the file at "
        f"'{DEFAULT_DATASET_REL}'."
    )
