"""Train and evaluate the detector: python -m training.main"""

import gc
import glob
import os
from datetime import datetime

import joblib
import matplotlib

matplotlib.use("Agg")  # figures are saved to files, no window is opened

import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.metrics import classification_report
from sklearn.preprocessing import LabelEncoder

from training.balancing import get_final_balanced_data
from training.config import (
    BATCH_SIZE,
    EPOCHS_NUMS,
    UNDERSAMP_RANK,
    USE_SMOTE_STRATEGY,
    USED_FILES,
    WINDOW_SIZE,
    path,
    target_dir,
)
from training.data_loader import create_windows, split_data
from training.evaluate import (
    generate_detailed_class_report,
    get_detailed_stats,
    plot_confusion_matrix_with_percentages,
    plot_learning_curve,
    plot_precision_recall,
    plot_roc_curve,
    run_pre_training_analysis,
)
from training.explain import explain_model_with_full_xai
from training.model import build_model
from training.preprocessing import apply_advanced_processing
from training.train import train_model
from training.utils import save_prediction_system


def main():
    # Load Data And Proccess

    files = glob.glob(path)
    print(f"Number of files found: {len(files)}")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    plot_dir = os.path.join(target_dir, f"model_plots_{timestamp}")
    os.makedirs(plot_dir, exist_ok=True)
    print(f"Created plot directory: {plot_dir}")

    all_files = glob.glob(path)
    le = LabelEncoder()
    le.fit(['BENIGN', 'BRUTE_FORCE', 'DDOS', 'DOS', 'MIRAI', 'RECON', 'SPOOFING', 'WEB_ATTACK'])

    X_reduced, y_reduced, _ = get_final_balanced_data(
        all_files,
        n_files=USED_FILES,
        le=le,
        target_rank=UNDERSAMP_RANK,
        ENABLE_SMOTE=USE_SMOTE_STRATEGY
    )
    print(f"Total used files: {USED_FILES}")

    X_train_raw, X_val_raw, X_test_raw, y_train_raw, y_val_raw, y_test = split_data(X_reduced, y_reduced)

    processed_data = apply_advanced_processing(
        X_train_raw, y_train_raw,
        X_val_raw, y_val_raw,
        X_test_raw, y_test,
        le,
        k_features=28
    )

    # Assuming 'processed_data' is the dictionary returned by your function
    if 'scaler' in processed_data:
        joblib.dump(processed_data['scaler'], 'scaler.joblib')
        print("Scaler saved as scaler.joblib")

    X_train_final, y_train_final = processed_data['train']
    X_val_final, y_val_final = processed_data['val']
    X_test_final, y_test_final = processed_data['test']
    feature_columns = processed_data['selected_features']

    #  Pre-Training Analysis Section

    print("Preparing for Pre-Training Analysis...")

    X_train_2d = np.squeeze(X_train_final)

    df_analysis = pd.DataFrame(X_train_2d, columns=feature_columns)
    df_analysis['label_name'] = le.inverse_transform(y_train_final)

    run_pre_training_analysis(
        X=X_train_2d,
        y=y_train_final,
        feature_names=feature_columns,
        label_column_name='label_name',
        df_sample=df_analysis.sample(min(20000, len(df_analysis))),
        save_dir=plot_dir
    )

    del df_analysis, X_train_2d
    gc.collect()

    # Create Window For Time Serias

    print(f"Creating windows  (Size: {WINDOW_SIZE})...")
    X_train_win, y_train_win = create_windows(
        X_train_final,
        y_train_final,
        window_size=WINDOW_SIZE
    )

    X_val_win, y_val_win = create_windows(X_val_final, y_val_final, window_size=WINDOW_SIZE)
    X_test_win, y_test_win = create_windows(X_test_final, y_test_final, window_size=WINDOW_SIZE)
    X_train_win = np.squeeze(X_train_win)
    X_val_win = np.squeeze(X_val_win)
    X_test_win = np.squeeze(X_test_win)

    print(f"X_train_win Shape: {X_train_win.shape}")
    print(f"X_val_win Shape: {X_val_win.shape}")

    # Build Model And Training

    train_ds = tf.data.Dataset.from_tensor_slices(
        (X_train_win, y_train_win)
    ).shuffle(50000).batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

    val_ds = tf.data.Dataset.from_tensor_slices((X_val_win, y_val_win))
    val_ds = val_ds.batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)
    N_FEATURES = X_train_final.shape[1]
    n_classes = len(le.classes_)
    model = build_model(window_size=WINDOW_SIZE, n_features=N_FEATURES, n_classes=n_classes)
    history = train_model(model, train_ds, val_ds, y_train_final, le,epochs_nums=EPOCHS_NUMS)

    # Results And Plots

    y_pred_probs = model.predict(X_test_win)
    y_pred_classes = np.argmax(y_pred_probs, axis=1)

    print(classification_report(y_test_win, y_pred_classes, target_names=[str(c) for c in le.classes_]))
    print(f"All results and model saved to: {plot_dir}")

    print("RUNNING COMPLETE ANALYSIS WITH PLOTS...")
    target_names_str = [str(c) for c in le.classes_]

    y_true_final = y_test_win

    print("==================================================")
    print("      FINAL MODEL PERFORMANCE ANALYSIS         ")
    print("==================================================")

    print(classification_report(y_true_final, y_pred_classes, target_names=target_names_str))

    final_stats = get_detailed_stats(y_true_final, y_pred_classes, y_pred_probs, le, save_dir=plot_dir)
    print("GENERATING PER-CLASS TABLES (TP/FP/FN/TN)...")

    generate_detailed_class_report(
        y_true=y_true_final,
        y_pred=y_pred_classes,
        class_names=le.classes_,
        save_dir=plot_dir
    )
    plot_learning_curve(history, save_dir=plot_dir)
    plot_confusion_matrix_with_percentages(y_true_final, y_pred_classes, le, save_dir=plot_dir)
    plot_roc_curve(y_true_final, y_pred_probs, le, save_dir=plot_dir)
    plot_precision_recall(y_true_final, y_pred_probs, le, plot_dir)
    system_config = {
        "window_size": WINDOW_SIZE,
        "batch_size": BATCH_SIZE,
        "smote_enabled": USE_SMOTE_STRATEGY,
        "undersampling_rank": UNDERSAMP_RANK,
        "total_files_used": USED_FILES
    }

    save_prediction_system(
        model=model,
        le=le,
        feature_columns=feature_columns,
        history=history,
        plot_dir=plot_dir,
        timestamp=timestamp,
        config_params=system_config
    )
    explain_model_with_full_xai(
        model=model,
        X_train_win=X_train_win,
        X_test_win=X_test_win,
        feature_names=processed_data['selected_features'],
        class_names=le.classes_,
        save_dir=plot_dir
    )
    print(f"ANALYSIS COMPLETE! All plots and stats are saved in: {plot_dir}")


if __name__ == "__main__":
    main()
