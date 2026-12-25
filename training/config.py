"""Training parameters and paths."""

import os

USE_SMOTE_STRATEGY = True
USED_FILES = 14
UNDERSAMP_RANK = 2
BATCH_SIZE = 256
WINDOW_SIZE = 10
EPOCHS_NUMS = 150

# Defaults are the Kaggle paths used by the original notebook.
target_dir = os.environ.get("TRAINING_OUTPUT_DIR", "/kaggle/working")
path = os.environ.get(
    "TRAINING_DATA_GLOB",
    "/kaggle/input/datasets/madhavmalhotra/unb-cic-iot-dataset/wataiData/csv/CICIoT2023/*.csv",
)
