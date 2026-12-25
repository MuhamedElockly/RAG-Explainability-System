# Configuration

Copy `.env.example` to `.env` in the project root and fill in what you need. `nids_explain/config.py` loads it before it reads any setting. Run the commands from the project root so the file is found.

## Core

| Variable | Default | Meaning |
|----------|---------|---------|
| `DATASET_CSV` | *(see `dataset.py`)* | Absolute or relative path to the flow-features CSV. If unset, code tries bundled/default paths. |
| `EXPLAIN_SEED` | `42` | RNG seed for reproducible blind windows and SHAP background sampling. |
| `BLIND_SAMPLE_COUNT` | `8` | Number of random windows sampled per run. |
| `WINDOW_ROWS` | `10` | Rows per sliding window (sequence length). |
| `BLIND_BACKGROUND_WINDOWS` | `24` | Extra random windows pooled with blind samples for Kernel SHAP background. |
| `CSV_READ_NROWS` | `800000` | Max rows read from CSV when loading (trim for faster experiments). |
| `INCIDENT_REPORTS_DIR` | `incident_reports` | Output directory for PDFs (relative to project root unless absolute). |

## SHAP

| Variable | Default | Meaning |
|----------|---------|---------|
| `TOP_SHAP_FEATURES` | `10` | How many top \|SHAP\| features to show and send to Gemini. |
| `SHAP_NSAMPLES` | `256` | Kernel SHAP `nsamples`. |
| `SHAP_BG_MAX` | `16` | Max background windows per explained instance (excluding self). |

## Gemini

| Variable | Default | Meaning |
|----------|---------|---------|
| `GEMINI_API_KEY` | — | Required for live LLM text (unless disabled). |
| `GEMINI_MODEL` | `gemini-2.5-flash` | Model id for `generate_content`. |
| `GEMINI_INTER_REQUEST_DELAY_SEC` | `4` | Pause between successive LLM calls in one run (reduces bursts). |
| `GEMINI_MAX_RETRIES` | `8` | Retries on 429 / quota with backoff. |
| `GEMINI_DISABLE` | — | Set to `1`, `true`, or `yes` to skip API calls and use built-in fallback narrative in PDFs. |

Free-tier quotas are tight (e.g. daily request limits per model). See [Gemini rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) and [usage dashboard](https://ai.dev/rate-limit).

## Legacy / housekeeping

| Variable | Meaning |
|----------|---------|
| `REPORT_FILENAME` | Used only by `fix_assets.py` with `CLEAN_REPORTS` for the legacy consolidated PDF name. |
| `CLEAN_REPORTS=1` | With `fix_assets.py`, removes legacy consolidated PDF and `incident_reports/*.pdf`. |
