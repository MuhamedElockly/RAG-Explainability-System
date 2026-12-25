"""Dataset loading, train/validation/test split and sliding windows."""

import glob

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split


def load_data(path, n_files=None):
    files = glob.glob(path)[:n_files]
    dfs = [pd.read_csv(f, low_memory=False) for f in files]

    return pd.concat(dfs, ignore_index=True)


def split_data(X, y):

    X_train_val, X_test, y_train_val, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    X_train, X_val, y_train, y_val = train_test_split(
        X_train_val, y_train_val,
        test_size=0.1,
        stratify=y_train_val,
        random_state=42
    )

    print(f"Split Complete (80/20 Ratio):")
    print(f"Train Samples: {len(X_train)} | Val Samples: {len(X_val)} | Test Samples: {len(X_test)}")

    return X_train, X_val, X_test, y_train, y_val, y_test


def create_windows(X_data, y_data, window_size=10):
    X_windows, y_windows, w_windows = [], [], []
    for i in range(len(X_data) - window_size + 1):
        X_windows.append(X_data[i : i + window_size])
        y_windows.append(y_data[i + window_size - 1])
    return np.array(X_windows), np.array(y_windows)
