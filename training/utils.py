"""Sanity checks and export of the trained system."""

import json
import os

import joblib
import numpy as np
import pandas as pd


def debug_split(y_train, y_val):
    print("--- Checking Split Distribution ---")
    train_dist = pd.Series(y_train).value_counts(normalize=True).sort_index()
    val_dist = pd.Series(y_val).value_counts(normalize=True).sort_index()

    debug_df = pd.DataFrame({'Train %': train_dist, 'Val %': val_dist})
    print(debug_df)

    if abs(train_dist - val_dist).max() > 0.1:
        print("WARNING: Train and Val distributions are too different!")
    else:
        print("Split distribution looks consistent.")


def debug_scaling(X_train, X_val):
    print("\n--- Checking Scaling Ranges ---")
    print(f"Train Mean: {X_train.mean():.4f} | Train Std: {X_train.std():.4f}")
    print(f"Val Mean: {X_val.mean():.4f} | Val Std: {X_val.std():.4f}")

    if abs(X_train.mean() - X_val.mean()) > 1.0:
        print("ERROR: Scaling mismatch! Val data is out of range.")
    else:
        print("Scaling looks stable.")


def debug_labels(y_train_encoded, le):
    print("\n--- Checking Label Encoding ---")
    print(f"Classes in Encoder: {le.classes_}")
    print(f"Unique in Train: {np.unique(y_train_encoded)}")

    if len(le.classes_) != len(np.unique(y_train_encoded)):
        print("ERROR: Some classes missing after SMOTE/Encoding!")
    else:
        print("Label encoding is consistent.")


def debug_model_input(model, X_train):
    print("\n--- Checking Model Architecture ---")
    print(f"Model Expected Input: {model.input_shape}")
    print(f"Actual Data Shape: {X_train.shape}")

    if model.input_shape[1:] != X_train.shape[1:]:
        print("ERROR: Shape mismatch between data and model!")
    else:
        print("Model input shape is correct.")


def save_prediction_system(model, le, feature_columns, history, plot_dir, timestamp, config_params):

    assets_dir = os.path.join(plot_dir, "production_assets")
    os.makedirs(assets_dir, exist_ok=True)

    print(f"Saving full prediction system to: {assets_dir}")

    model_filename = f"iot_model_{timestamp}.keras"
    model_path = os.path.join(plot_dir, model_filename)
    model.save(model_path)
    print(f"  - Model saved: {model_filename}")

    encoder_path = os.path.join(assets_dir, "label_encoder.joblib")
    joblib.dump(le, encoder_path)
    print("  - Label Encoder saved.")

    features_path = os.path.join(assets_dir, "feature_names.joblib")
    joblib.dump(feature_columns, features_path)
    print("  - Feature names saved.")

    history_path = os.path.join(assets_dir, "training_history.json")
    with open(history_path, 'w') as f:
        json.dump(history.history, f)
    print("  - Training history saved.")

    metadata = {
        "timestamp": timestamp,
        "model_file": model_filename,
        "n_features": len(feature_columns),
        "classes": list(le.classes_),
        **config_params
    }
    metadata_path = os.path.join(assets_dir, "system_metadata.json")
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=4)
    print("  - System metadata saved.")

    print(f"System successfully archived in: {plot_dir}")
    return assets_dir
