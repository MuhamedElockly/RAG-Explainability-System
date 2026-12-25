# RAG Explainability System for IoT Intrusion Detection

A deep learning model detects attacks in IoT network traffic. This system then explains each detection: which features drove it (SHAP), what is known about that attack (RAG), and what it means in plain language (LLM). The result is one PDF report per incident.

The repository contains both parts of the work:

| Part | Folder | What it does |
|------|--------|--------------|
| **1. Model training** | [`training/`](training/) | Trains the TCN-BiLSTM-Attention detector on CICIoT2023. Includes the [original notebook](training/notebooks/TCN_BiLSTM_Attention.ipynb). |
| **2. RAG explainability** | [`nids_explain/`](nids_explain/) | Loads the trained model, explains its predictions and writes the reports. |

The trained model is included in [`model_artifacts/`](model_artifacts/), so part 2 runs without training first.

## Workflow

```mermaid
flowchart TB
  subgraph T["1. Model training (training/)"]
    direction LR
    A[CICIoT2023 CSV files] --> B[Group labels into 8 classes]
    B --> C[Balance and split]
    C --> D[Select 28 features and scale]
    D --> E[Windows of 10 rows]
    E --> F[Train TCN-BiLSTM-Attention]
  end
  subgraph R["2. RAG explainability (nids_explain/)"]
    direction LR
    H[Flow features] --> I[Predict class]
    I -->|BENIGN| J[No report]
    I -->|Attack| K[Kernel SHAP]
    K --> L[Retrieve attack knowledge]
    L --> M[LLM explanation]
    M --> N[PDF report]
  end
  T -->|"model_artifacts/"| R
```

For each window of traffic, the explainability system works as follows:

1. **Predict.** The model reads 10 rows of 28 features and returns a probability for each class. It never sees the dataset label.
2. **Filter.** Windows predicted as `BENIGN` stop here. Every other class continues.
3. **Attribute.** Kernel SHAP measures how much each feature raised or lowered the probability of the predicted class.
4. **Retrieve.** The predicted class and the top SHAP features form a query to a Chroma vector store of attack descriptions.
5. **Explain.** Gemini receives the prediction, the SHAP values and the retrieved text, and writes the explanation.
6. **Report.** Everything is saved as a PDF in `incident_reports/`.

## Sample report

| Page 1: prediction, SHAP values, explanation | Page 2: retrieved knowledge |
|---|---|
| ![Report page 1](docs/images/sample_report_page1.png) | ![Report page 2](docs/images/sample_report_page2.png) |

The prediction, SHAP values and retrieved text come from a run of release `v1.0-submission`; newer reports also print the sources of each passage. The explanation text in this sample was written by Claude in place of Gemini, as the report states.

### How to read a report

| Part of the report | Meaning |
|--------------------|---------|
| **Predicted class** | The class with the highest probability for this window. |
| **Model confidence** | The probability of that class, from the model's softmax output. It shows how sure the model is, not whether the prediction is correct. |
| **Top-3 probabilities** | The three most likely classes. Close values mean the model hesitated between them. |
| **SHAP chart** | The features with the largest effect. Bars to the right raised the probability of the predicted class, bars to the left lowered it. |
| **Explanation** | The LLM's plain-language reading of the prediction, the SHAP values and the retrieved text. |
| **Reference knowledge** | The passages retrieved from the knowledge corpus, each with its sources, so the explanation can be checked against them. |

Each report covers one window. A run samples 8 random windows by default and writes a report for each one predicted as an attack.

## Quick start

Python 3.10 or later. A GPU is optional for the explainability system and recommended for training.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
```

**Run the explainability system**

1. Download a CSV file of [CICIoT2023](https://www.unb.ca/cic/datasets/iotdataset-2023.html). The data is not included here.
2. Copy `.env.example` to `.env` and set:

   ```text
   DATASET_CSV=path/to/file.csv
   GEMINI_API_KEY=your-key
   ```

   To run without an API key, set `GEMINI_DISABLE=1`. The reports then use a built-in text template instead of an LLM.
3. Run:

   ```bash
   python test_model.py
   ```

The first run downloads the embedding model and builds the vector store. All settings are listed in [docs/CONFIGURATION.md](docs/CONFIGURATION.md).

**Train the model**

```bash
python -m training.main
```

The data paths, hyperparameters and steps are in [training/README.md](training/README.md).

## Repository structure

```text
training/                 Part 1: model training
  notebooks/                Original notebook
  main.py                   Runs the full training pipeline
  config.py                 Parameters and paths
  data_loader.py            Loading, splitting, sliding windows
  preprocessing.py          Label grouping, feature selection, scaling
  balancing.py              Undersampling and SMOTE
  model.py, train.py        Network and training loop
  evaluate.py, explain.py   Metrics, plots, dataset-level SHAP
  utils.py                  Checks, saving the trained system

nids_explain/             Part 2: RAG explainability system
  pipeline.py               Runs all steps in order
  config.py                 Paths and settings
  data/                     Dataset loading and window sampling
  model/                    Model loading
  explain/                  Kernel SHAP
  llm/                      Retrieval, Gemini and the knowledge corpus
  report/                   PDF report

model_artifacts/          Trained model, scaler, label encoder, feature names
docs/                     RAG design, configuration, images
test_model.py             Entry point of the explainability system
export_attack_sample.py   Optional: creates a small attack-only CSV
fix_assets.py             Optional: checks the model files
```

## Model

| Item | Value |
|------|-------|
| Architecture | TCN and BiLSTM branches, softmax attention over time, dense classifier |
| Input | Window of 10 rows with 28 features |
| Output | `BENIGN`, `BRUTE_FORCE`, `DDOS`, `DOS`, `MIRAI`, `RECON`, `SPOOFING`, `WEB_ATTACK` |
| Dataset | CICIoT2023: 33 attack types and benign traffic, grouped into the 8 classes |

## Retrieval

| Item | Value |
|------|-------|
| Knowledge corpus | 8 Markdown files, one per class; 57 sections, each one chunk with its own source links |
| Corpus sources | CICIoT2023 paper, MITRE ATT&CK, CISA, NIST SP 800-94, OWASP, RFC 3833, 4732 and 4987, USENIX Security study of Mirai |
| Embedding model | `all-MiniLM-L6-v2` |
| Vector store | Chroma |
| Retrieved text | 6 chunks: up to 4 from the predicted class, the rest from the whole corpus |
| LLM | Gemini 2.5 Flash (configurable) |

The full design is in [docs/RAG_SYSTEM.md](docs/RAG_SYSTEM.md).

## Known limitations

- **The included model predates a label fix.** It was trained with the original notebook, where five label names did not match the dataset: `DDoS-RSTFINFlood`, `MITM-ArpSpoofing`, `VulnerabilityScan`, `SqlInjection` and `Uploading_Attack`. Those attacks were grouped under `BENIGN`, so the included model does not detect them reliably. The code in `training/` and `nids_explain/` now uses the dataset's names; the model needs retraining to benefit from it.
- **Balancing order.** Undersampling and SMOTE run before the train/validation/test split.
- **Offline input.** The system reads feature CSV files. It does not capture live packets or extract features from them.
- **SHAP values are approximate.** They describe the model's behavior, not the cause of the traffic.

## Dataset reference

CICIoT2023 dataset, Canadian Institute for Cybersecurity, University of New Brunswick. Available from: <https://www.unb.ca/cic/datasets/iotdataset-2023.html>

E. C. P. Neto, S. Dadkhah, R. Ferreira, A. Zohourian, R. Lu and A. A. Ghorbani, "CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in IoT Environment," *Sensors*, vol. 23, no. 13, 5941, 2023. <https://doi.org/10.3390/s23135941>

## License

The code is released under the [MIT License](LICENSE). The dataset is not part of this repository and has its own terms.
