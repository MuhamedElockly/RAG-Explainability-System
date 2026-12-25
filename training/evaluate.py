"""Pre-training analysis, metrics, per-class tables and plots."""

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    auc,
    average_precision_score,
    cohen_kappa_score,
    confusion_matrix,
    f1_score,
    matthews_corrcoef,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.preprocessing import label_binarize


def run_pre_training_analysis(X, y, feature_names, label_column_name, df_sample, save_dir):
    print("Starting Pre-Training Data Analytics...")

    # --- 1. Feature Importance (Random Forest) ---
    rf = RandomForestClassifier(n_estimators=50, random_state=42, n_jobs=-1)
    rf.fit(X, y)

    importances = rf.feature_importances_
    indices = np.argsort(importances)[::-1]

    plt.figure(figsize=(10, 6))

    y_labels = [feature_names[i] for i in indices[:25]]
    sns.barplot(x=importances[indices][:25], y=y_labels, hue=y_labels, palette="mako", legend=False)

    plt.title("Top 25 Impactful Features", fontsize=16, fontweight='bold')
    plt.savefig(os.path.join(save_dir, "feature_importance.png"), dpi=300, bbox_inches='tight')
    plt.close()

    plt.figure(figsize=(12, 10))
    sns.heatmap(df_sample[feature_names].corr(), cmap='RdBu_r', center=0, annot=False)
    plt.title("Feature Correlation Matrix", fontsize=16, fontweight='bold')
    plt.savefig(os.path.join(save_dir, "correlation_heatmap.png"), dpi=300, bbox_inches='tight')
    plt.close()

    top_f = feature_names[indices[0]]
    plt.figure(figsize=(12, 6))

    sns.violinplot(data=df_sample, x=label_column_name, y=top_f, hue=label_column_name, palette="Set2", legend=False)

    plt.xticks(rotation=45)
    plt.title(f"Distribution Density of {top_f} across Classes", fontsize=16, fontweight='bold')
    plt.savefig(os.path.join(save_dir, "feature_distribution_violin.png"), dpi=300, bbox_inches='tight')
    plt.close()

    print(f"Pre-training analytics saved to: {save_dir}")


def plot_learning_curve(history, save_dir=None, filename='learning_curve_final.png'):

    plt.rcParams.update({
        'font.size': 16,
        'font.weight': 'bold',
        'axes.labelweight': 'bold',
        'axes.titleweight': 'bold',
        'axes.linewidth': 2.5
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(22, 10))

    ax1.plot(history.history['loss'], label='Train Loss',
             linewidth=4, marker='o', markersize=10, color='#1f77b4')

    ax1.plot(history.history['val_loss'], label='Val Loss',
             linewidth=4, marker='s', markersize=10, linestyle='--', color='#d62728')

    ax1.set_title("ACCURACY VS. VALIDATION LOSS", fontsize=24, pad=25)
    ax1.set_xlabel("Epochs", fontsize=20, labelpad=15)
    ax1.set_ylabel("Loss Value", fontsize=20, labelpad=15)
    ax1.legend(loc='upper right', fontsize=16, frameon=True, shadow=True)
    ax1.grid(True, which='major', linestyle='-', alpha=0.4, linewidth=1.5)

    ax2.plot(history.history['accuracy'], label='Training Accuracy',
             linewidth=4, marker='o', markersize=10, color='#1f77b4')

    ax2.plot(history.history['val_accuracy'], label='Validation Accuracy',
             linewidth=4, marker='o', markersize=10, linestyle='-', color='#ff7f0e')

    ax2.set_title("ACCURACY VS. VALIDATION ACCURACY", fontsize=24, pad=25)
    ax2.set_xlabel("Epochs", fontsize=20, labelpad=15)
    ax2.set_ylabel("Accuracy Value", fontsize=20, labelpad=15)
    ax2.legend(loc='lower right', fontsize=16, frameon=True, shadow=True)
    ax2.grid(True, which='major', linestyle='-', alpha=0.4, linewidth=1.5)

    plt.tight_layout(pad=6.0)

    if save_dir:
        os.makedirs(save_dir, exist_ok=True)
        full_path = os.path.join(save_dir, filename)
    else:
        full_path = filename

    plt.savefig(full_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.show()
    plt.close()
    print(f"Saved Successfully: {full_path}")


def plot_confusion_matrix_with_percentages(y_test, y_pred_classes, le, save_dir=None, filename='confusion_matrix_detailed.png'):

    cm = confusion_matrix(y_test, y_pred_classes)

    plt.figure(figsize=(18, 14))

    sns.heatmap(cm,
                cmap="viridis",
                annot=True,
                fmt='d',
                annot_kws={"size": 15, "weight": "bold"},
                xticklabels=le.classes_,
                yticklabels=le.classes_,
                linewidths=0.5,
                linecolor='gray',
                square=True,
                cbar_kws={'shrink': 0.75})

    plt.xticks(rotation=45, ha='right', fontsize=16, fontweight='bold')

    plt.yticks(rotation=0, fontsize=16, fontweight='bold')

    plt.xlabel("Predicted Label", fontsize=18, fontweight='bold', labelpad=20)

    plt.ylabel("True Label", fontsize=18, fontweight='bold', labelpad=20)

    plt.title("Confusion Matrix - IoT Intrusion Detection", fontsize=22, fontweight='bold', pad=30)

    plt.tight_layout()

    if save_dir:
        os.makedirs(save_dir, exist_ok=True)
        full_path = os.path.join(save_dir, filename)
    else:
        full_path = filename

    plt.savefig(full_path, dpi=300, bbox_inches='tight')
    plt.show()


def plot_roc_curve(y_test, y_pred_probs, le, save_dir=None, filename='roc_curve.png'):
    if len(le.classes_) == 2:
        fpr, tpr, _ = roc_curve(y_test, y_pred_probs[:, 1])
        auc_score = auc(fpr, tpr)
        plt.figure(figsize=(8, 6))
        plt.plot(fpr, tpr, label=f"ROC Curve (AUC = {auc_score:.4f})", color="blue")
        plt.plot([0, 1], [0, 1], 'k--')
        plt.xlabel("False Positive Rate")
        plt.ylabel("True Positive Rate")
        plt.title("ROC Curve (Binary)")
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize='x-small', ncol=1)
        plt.tight_layout()

        # Ensure directory exists
        if save_dir:
            os.makedirs(save_dir, exist_ok=True)  # ADD THIS LINE
            full_path = os.path.join(save_dir, filename)
        else:
            full_path = filename

        plt.savefig(full_path, dpi=300, bbox_inches='tight', format='png')
        plt.close()
        print(f"Saved: {full_path}")

    else:
        y_test_bin = label_binarize(y_test, classes=range(len(le.classes_)))
        n_classes = y_test_bin.shape[1]

        cmap = plt.get_cmap('tab20', n_classes)
        plt.figure(figsize=(12, 8))
        for i in range(n_classes):
            fpr, tpr, _ = roc_curve(y_test_bin[:, i], y_pred_probs[:, i])
            roc_auc = auc(fpr, tpr)
            plt.plot(fpr, tpr,
                     label=f"{le.classes_[i]} (AUC = {roc_auc:.2f})",
                     color=cmap(i),
                     linewidth=2)

        plt.plot([0, 1], [0, 1], 'k--', lw=1)
        plt.xlabel("False Positive Rate")
        plt.ylabel("True Positive Rate")
        plt.title("ROC Curve (Multi-Class OVR)")
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize='x-small', ncol=1)
        plt.tight_layout()

        if save_dir:
            os.makedirs(save_dir, exist_ok=True)
            full_path = os.path.join(save_dir, filename)
        else:
            full_path = filename

        plt.savefig(full_path, dpi=300, bbox_inches='tight', format='png')
        plt.close()
        print(f"Saved: {full_path}")


def plot_precision_recall(y_test, y_pred_probs, le, save_dir):
    n_classes = len(le.classes_)
    plt.figure(figsize=(10, 8))

    if n_classes == 2:

        probs = y_pred_probs[:, 1] if y_pred_probs.ndim > 1 else y_pred_probs
        precision, recall, _ = precision_recall_curve(y_test, probs)
        avg_prec = average_precision_score(y_test, probs)
        plt.plot(recall, precision, label=f'Binary Class (AP = {avg_prec:.2f})', color='blue', lw=3)
    else:

        y_test_bin = label_binarize(y_test, classes=range(n_classes))
        for i in range(n_classes):
            precision, recall, _ = precision_recall_curve(y_test_bin[:, i], y_pred_probs[:, i])
            avg_prec = average_precision_score(y_test_bin[:, i], y_pred_probs[:, i])
            plt.plot(recall, precision, label=f'{le.classes_[i]} (AP = {avg_prec:.2f})', lw=2)

    plt.xlabel('Recall', fontsize=12, fontweight='bold')
    plt.ylabel('Precision', fontsize=12, fontweight='bold')
    plt.title(f'Precision-Recall Curve ({"Binary" if n_classes==2 else "Multiclass"})', fontsize=16, fontweight='bold')
    plt.legend(loc='best', fontsize='small')
    plt.grid(alpha=0.3)

    if save_dir:
        plt.savefig(os.path.join(save_dir, "precision_recall_curve.png"), dpi=300, bbox_inches='tight')
    plt.close()


def get_detailed_stats(y_test, y_pred_classes, y_pred_probs, le, save_dir=None):

    acc = accuracy_score(y_test, y_pred_classes)
    mcc = matthews_corrcoef(y_test, y_pred_classes)
    kappa = cohen_kappa_score(y_test, y_pred_classes)

    n_classes = len(le.classes_)

    if n_classes <= 2:

        prec = precision_score(y_test, y_pred_classes)
        rec = recall_score(y_test, y_pred_classes)
        f1 = f1_score(y_test, y_pred_classes)
        probs_for_auc = y_pred_probs[:, 1] if y_pred_probs.ndim > 1 else y_pred_probs
        auc_val = roc_auc_score(y_test, probs_for_auc)
        mode_label = "BINARY"
    else:
        prec = precision_score(y_test, y_pred_classes, average='macro', zero_division=0)
        rec = recall_score(y_test, y_pred_classes, average='macro')
        f1 = f1_score(y_test, y_pred_classes, average='macro')
        auc_val = roc_auc_score(y_test, y_pred_probs, multi_class='ovr', average='macro')
        mode_label = "MULTICLASS"

    report_output = (
        "\n" + "="*50 + "\n"
        f"PERFORMANCE REPORT ({mode_label} MODE)\n"
        + "="*50 + "\n"
        f"Accuracy       : {acc:.4%}\n"
        f"Precision      : {prec:.4%}\n"
        f"Recall         : {rec:.4%}\n"
        f"F1-Score       : {f1:.4%}\n"
        f"AUC Score      : {auc_val:.4f}\n"
        f"MCC Score      : {mcc:.4f}\n"
        f"Kappa Score    : {kappa:.4f}\n"
        + "="*50
    )

    print(report_output)

    if save_dir:
        file_path = os.path.join(save_dir, "detailed_stats.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(report_output)

    return {"accuracy": acc, "mcc": mcc, "kappa": kappa, "auc": auc_val}


def generate_detailed_class_report(y_true, y_pred, class_names, save_dir=None):
    """
    Generate detailed per-class performance tables (Table 6 & Table 7 style).
    Includes TP, FP, FN, TN counts and Acc, Prec, Rec, F1 percentages.
    """
    # 1. Calculate Confusion Matrix
    cm = confusion_matrix(y_true, y_pred)

    # 2. Calculate TP, FP, FN, TN for each class (One-vs-Rest)
    # TP: Diagonal elements
    TP = np.diag(cm)
    # FP: Sum of column - TP
    FP = cm.sum(axis=0) - TP
    # FN: Sum of row - TP
    FN = cm.sum(axis=1) - TP
    # TN: Total samples - (TP + FP + FN)
    TN = cm.sum() - (TP + FP + FN)

    # 3. Calculate Metrics per Class
    # Avoid division by zero using tiny epsilon or numpy handling
    with np.errstate(divide='ignore', invalid='ignore'):
        # Accuracy per class = (TP + TN) / Total
        acc = (TP + TN) / (TP + FP + FN + TN)
        # Precision = TP / (TP + FP)
        prec = TP / (TP + FP)
        # Recall = TP / (TP + FN)
        rec = TP / (TP + FN)
        # F1 Score = 2 * (Prec * Rec) / (Prec + Rec)
        f1 = 2 * (prec * rec) / (prec + rec)

    # Handle NaNs (if any count is 0)
    acc = np.nan_to_num(acc)
    prec = np.nan_to_num(prec)
    rec = np.nan_to_num(rec)
    f1 = np.nan_to_num(f1)

    # 4. Create DataFrames for Display

    # --- Table 6 Style: Counts ---
    df_counts = pd.DataFrame({
        'Class': class_names,
        'TP': TP,
        'FN': FN,
        'FP': FP,
        'TN': TN
    })

    # --- Table 7 Style: Performance (%) ---
    df_perf = pd.DataFrame({
        'Class': class_names,
        'Acc(%)': np.round(acc * 100, 2),
        'Pr(%)': np.round(prec * 100, 2),
        'Rc(%)': np.round(rec * 100, 2),
        'F1(%)': np.round(f1 * 100, 2)
    })

    # 5. Define Explanatory Text
    definitions = (
        "CONFUSION MATRIX METRICS DEFINITIONS:\n"
        "1. True Positive (TP): Correctly predicted instances for the specific class.\n"
        "2. False Positive (FP): Incorrectly predicted as target class (Sum of Column - TP).\n"
        "3. False Negative (FN): Target class predicted as something else (Sum of Row - TP).\n"
        "4. True Negative (TN): Correctly predicted as NOT belonging to target class.\n"
    )

    # 6. Formatting Output
    output_str = []
    output_str.append("\n" + "="*60)
    output_str.append("DETAILED PER-CLASS ANALYSIS")
    output_str.append("="*60)
    output_str.append("\n" + definitions + "\n")

    output_str.append(f"Table 6. Calculation of the confusion matrix (Counts):\n{'-'*60}")
    output_str.append(df_counts.to_string(index=False))

    output_str.append(f"\n\nTable 7. Performance results for each class (%):\n{'-'*60}")
    output_str.append(df_perf.to_string(index=False))
    output_str.append("\n" + "="*60 + "\n")

    full_report = "\n".join(output_str)
    print(full_report)

    # 7. Save to file
    if save_dir:
        file_path = os.path.join(save_dir, "per_class_detailed_stats.txt")
        csv_path_counts = os.path.join(save_dir, "table6_counts.csv")
        csv_path_perf = os.path.join(save_dir, "table7_performance.csv")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(full_report)

        # Optional: Save as CSV for easier copy-pasting to papers
        df_counts.to_csv(csv_path_counts, index=False)
        df_perf.to_csv(csv_path_perf, index=False)
        print(f"Detailed tables saved to: {file_path}")

    return df_counts, df_perf
