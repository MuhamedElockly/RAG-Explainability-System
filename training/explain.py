"""SHAP (GradientExplainer) plots for the trained model."""

import os

import matplotlib.pyplot as plt
import numpy as np
import shap


def explain_model_with_full_xai(model, X_train_win, X_test_win, feature_names, class_names, samples=50, save_dir='plots'):
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    print(f"Starting SHAP Analysis... Plots will be saved in: {save_dir}")

    rng = np.random.default_rng()
    bg_indices = rng.choice(X_train_win.shape[0], min(samples, X_train_win.shape[0]), replace=False)
    background = X_train_win[bg_indices]

    test_indices = rng.choice(X_test_win.shape[0], min(20, X_test_win.shape[0]), replace=False)
    test_samples = X_test_win[test_indices]

    explainer = shap.GradientExplainer(model, background)

    shap_values = explainer.shap_values(test_samples)

    if not isinstance(shap_values, list):

        if len(shap_values.shape) == 4:

            shap_values_list = [shap_values[:,:,:,i] for i in range(shap_values.shape[-1])]
        else:
            shap_values_list = [shap_values]
    else:
        shap_values_list = shap_values

    shap_values_2d = [np.mean(v.numpy() if hasattr(v, 'numpy') else v, axis=1) for v in shap_values_list]
    test_samples_2d = np.mean(test_samples, axis=1)
    feature_names_list = list(feature_names)

    print("Generating Global Bar Plot...")
    plt.figure(figsize=(14, 10))

    shap.summary_plot(shap_values_2d, test_samples_2d,
                      feature_names=feature_names_list,
                      class_names=class_names,
                      plot_type="bar",
                      show=False)
    plt.title("Global Feature Importance per Class", fontsize=16)
    plt.savefig(os.path.join(save_dir, 'xai_global_bar_plot.png'), bbox_inches='tight', dpi=300)
    plt.close()

    for i in range(len(shap_values_2d)):

        current_class_name = class_names[i] if i < len(class_names) else f"Class {i}"

        print(f"Generating Summary Plot for: {current_class_name}...")
        plt.figure(figsize=(12, 8))
        shap.summary_plot(shap_values_2d[i], test_samples_2d,
                          feature_names=feature_names_list,
                          show=False)
        plt.title(f"Feature Impact for {current_class_name}", fontsize=16)
        plt.savefig(os.path.join(save_dir, f'xai_summary_plot_{current_class_name}.png'), bbox_inches='tight', dpi=300)
        plt.close()

    print(f"XAI Analysis Complete. All classes processed. Files in: {save_dir}")
