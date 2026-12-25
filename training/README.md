# TCN-BiLSTM-Attention model: training code

Python version of [notebooks/TCN_BiLSTM_Attention.ipynb](notebooks/TCN_BiLSTM_Attention.ipynb), split into modules.

The logic is the same as in the notebook, with one correction: in `preprocessing.py`, five label names now match the dataset files, and an unknown label stops the run instead of being counted as `BENIGN`. The notebook is kept as it was when the included model was trained.

## Files

| File | Content |
|------|---------|
| `config.py` | Parameters and paths |
| `data_loader.py` | CSV loading, train/validation/test split, sliding windows |
| `preprocessing.py` | Label grouping into 8 classes, cleaning, feature selection, scaling |
| `balancing.py` | Cascading undersampling and SMOTE |
| `model.py` | Network definition |
| `train.py` | Training loop (early stopping, learning-rate reduction) |
| `evaluate.py` | Metrics, per-class tables, plots |
| `explain.py` | Dataset-level SHAP plots (GradientExplainer) |
| `utils.py` | Sanity checks, saving the trained system |
| `main.py` | Runs the whole pipeline |

## Pipeline order

1. Load 14 CSV files and group the labels into 8 classes.
2. Balance the data: cascading undersampling in each file, then SMOTE on the merged data.
3. Split into 72% train, 8% validation and 20% test (stratified).
4. Select 28 features with a Random Forest fitted on the training split.
5. Standardize the features with a scaler fitted on the training split.
6. Build sliding windows of 10 rows; a window takes the label of its last row.
7. Train, evaluate, save the plots, and compute SHAP values.

## Model

| Part | Layers |
|------|--------|
| TCN branch | Two residual blocks of Conv1D (64 filters, dilation 1; 128 filters, dilation 2), kernel size 3, dropout 0.2 |
| BiLSTM branch | Bidirectional LSTM with 64 units, batch normalization |
| Attention | Both branches concatenated, Conv1D (128), softmax attention over time, weighted sum |
| Classifier | Dense 256, batch normalization, dropout 0.4, softmax over 8 classes |

## Hyperparameters

| Parameter | Value |
|-----------|-------|
| Window size | 10 |
| Batch size | 256 |
| Maximum epochs | 150 (early stopping, patience 10) |
| Optimizer | Adam, learning rate 0.001 |
| Learning-rate reduction | Factor 0.2, patience 5, minimum 0.00001 |
| Loss | Sparse categorical cross-entropy |

## Dataset

[CICIoT2023](https://www.unb.ca/cic/datasets/iotdataset-2023.html) (University of New Brunswick), in the Kaggle copy `madhavmalhotra/unb-cic-iot-dataset`. The data is not included here.

## Running

From the project root, after `pip install -r requirements.txt`:

```bash
# Windows
set TRAINING_DATA_GLOB=C:\path\to\CICIoT2023\*.csv
set TRAINING_OUTPUT_DIR=outputs
python -m training.main
```

Without these variables the Kaggle paths of the notebook are used. A GPU is recommended: the full run took about two and a half hours on Kaggle.

Results are written to `model_plots_<timestamp>/` in the output folder. `scaler.joblib` is written to the folder the command runs from.

## Using a new model in the explainability system

Copy the `.keras` file, `scaler.joblib`, and `label_encoder.joblib` and `feature_names.joblib` (from `production_assets/`) into `model_artifacts/`, then set `MODEL_FILENAME` in `nids_explain/config.py`.
