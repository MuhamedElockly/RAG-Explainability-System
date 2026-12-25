"""Cascading undersampling and SMOTE oversampling."""

import gc

import numpy as np
import pandas as pd
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler

from training.preprocessing import preprocess_multiclass_paper


def apply_cascading_undersampling(X, y, le, target_rank_index=2):
    counts = np.bincount(y, minlength=len(le.classes_))
    sorted_indices = np.argsort(counts)[::-1]
    base_class_idx = sorted_indices[target_rank_index]
    base_count = counts[base_class_idx]

    under_strategy = {}
    multiplier = 1

    for i in range(target_rank_index, -1, -1):
        class_idx = sorted_indices[i]
        target_n = int(base_count * multiplier)

        if counts[class_idx] > target_n:
            under_strategy[class_idx] = target_n

        multiplier *= 2

    if under_strategy:
        rus = RandomUnderSampler(sampling_strategy=under_strategy, random_state=42)
        X_reduced, y_reduced = rus.fit_resample(X, y)
    else:
        X_reduced, y_reduced = X, y

    return X_reduced, y_reduced, base_count


def get_final_balanced_data(all_files, n_files, le, target_rank=2, ENABLE_SMOTE=True):
    X_list, y_list = [], []
    final_columns = None
    total_original_counts = np.zeros(len(le.classes_), dtype=int)

    for f_path in all_files[:n_files]:
        df_tmp = pd.read_csv(f_path)
        X_raw_tmp, y_raw_tmp, _ = preprocess_multiclass_paper(df_tmp, le=le)
        total_original_counts += np.bincount(y_raw_tmp, minlength=len(le.classes_))

        if final_columns is None:
            final_columns = X_raw_tmp.columns.tolist()

        X_raw_tmp = X_raw_tmp.reindex(columns=final_columns, fill_value=0)

        X_red_tmp, y_red_tmp, _ = apply_cascading_undersampling(X_raw_tmp, y_raw_tmp, le, target_rank)

        X_list.append(X_red_tmp)
        y_list.append(y_red_tmp)
        del df_tmp; gc.collect()

    X_final = pd.concat(X_list, axis=0, ignore_index=True)
    y_final = np.concatenate(y_list)
    counts_after_under = np.bincount(y_final)

    sorted_indices_final = np.argsort(counts_after_under)[::-1]
    target_base_size = counts_after_under[sorted_indices_final[target_rank]]

    if ENABLE_SMOTE:
        print(f"\nSMOTE Target: {target_base_size} (Level of rank {target_rank} class)")

        smote_strategy = {}
        for i in range(target_rank + 1, len(le.classes_)):
            class_idx = sorted_indices_final[i]
            if counts_after_under[class_idx] < target_base_size:
                smote_strategy[class_idx] = target_base_size

        if smote_strategy:
            sm = SMOTE(sampling_strategy=smote_strategy, random_state=42, k_neighbors=3)
            X_final, y_final = sm.fit_resample(X_final, y_final)
            print("SMOTE Complete: Small classes are now balanced with the base class.")

    final_counts = np.bincount(y_final)
    total_raw = np.sum(total_original_counts)
    total_pre_smote = len(counts_after_under.nonzero()[0])
    total_pre_smote = np.sum(counts_after_under)
    total_post_smote = np.sum(final_counts)

    class_names = le.classes_
    print("\n" + "FINAL BALANCED REPORT ".center(85, "="))
    print(f"{'Class Name':<20} | {'Original':<12} | {'After Under':<12} | {'Final (SMOTE)':<12}")
    print("-" * 85)
    for i, name in enumerate(class_names):
        print(f"{name:<20} | {total_original_counts[i]:<12,} | {counts_after_under[i]:<12,} | {final_counts[i]:<12,}")

    print("-" * 85)
    print(f"SUMMARY: Original: {total_raw:,} | Pre-SMOTE: {total_pre_smote:,} | Final Total: {total_post_smote:,}")
    print("".center(85, "=") + "\n")

    return X_final, y_final, target_base_size
