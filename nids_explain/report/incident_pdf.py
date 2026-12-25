"""One PDF per incident: summary, SHAP attributions, narrative and retrieved knowledge (A4)."""

import re
import textwrap
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

from nids_explain.config import RAG_PDF_CONTEXT_MAX_CHARS

_PAGE = (8.27, 11.69)
_LEFT, _RIGHT = 0.09, 0.91
_TOP, _BOTTOM = 0.905, 0.06
_NAVY = "#123456"
_INK = "#1c1f23"
_MUTED = "#5f6670"
_RULE = "#d5d9de"
_UP, _DOWN = "#2a78d6", "#dc3c3d"  # pushes the predicted class up / down
_CHUNK_HEADER = re.compile(r"^\[Source rank (\d+): chunk_id=(.+?) · section=(.+?)\]\n", re.S)


def _safe_filename_token(name: str) -> str:
    s = re.sub(r"[^\w\-]+", "_", str(name).strip())
    return s[:64] or "class"


class _Report:
    """Writes text top to bottom and opens a new page when the current one is full."""

    def __init__(self, pdf, header: str):
        self.pdf, self.header, self.page, self.fig = pdf, header, 0, None
        self.new_page()

    def new_page(self):
        self.close_page()
        self.page += 1
        self.fig = plt.figure(figsize=_PAGE, facecolor="white")
        self.fig.text(_LEFT, 0.945, self.header, fontsize=8.5, color=_MUTED, va="center")
        self.fig.text(_RIGHT, 0.945, f"Page {self.page}", fontsize=8.5, color=_MUTED, va="center", ha="right")
        self.rule(0.93)
        self.y = _TOP

    def close_page(self):
        if self.fig is not None:
            self.pdf.savefig(self.fig)
            plt.close(self.fig)
            self.fig = None

    def rule(self, y):
        self.fig.add_artist(Line2D([_LEFT, _RIGHT], [y, y], color=_RULE, linewidth=0.8))

    def need(self, height):
        if self.y - height < _BOTTOM:
            self.new_page()

    def space(self, height):
        self.y -= height

    def text(self, value, size=10, color=_INK, weight="normal", style="normal", width=92, leading=1.4):
        step = size * leading / 72 / _PAGE[1]
        for line in textwrap.wrap(value, width) or [""]:
            self.need(step)
            self.fig.text(
                _LEFT, self.y, line, fontsize=size, color=color, weight=weight, style=style,
                va="top", parse_math=False,
            )
            self.y -= step

    def heading(self, value, keep=0.08):
        self.need(keep)
        self.text(value, size=14, color=_NAVY, weight="bold", width=70)
        self.space(0.006)


def _parse_chunks(rag_context: str) -> list:
    """Split the retrieved context into (rank, chunk id, section, body)."""
    chunks = []
    for block in rag_context.split("\n\n---\n\n"):
        m = _CHUNK_HEADER.match(block)
        if m:
            body = re.sub(r"^Attack coarse class: .*?\n\n", "", block[m.end():], count=1, flags=re.S)
            body = re.sub(r"^#+\s*", "", body.strip(), flags=re.M)
            chunks.append((m.group(1), m.group(2), m.group(3), body))
        elif block.strip():
            chunks.append((None, None, None, block.strip()))
    return chunks


def _summary(r: _Report, predicted_class, confidence_pct, top3_str, meta, generated):
    r.text("Incident explanation report", size=20, color=_NAVY, weight="bold", width=60)
    r.space(0.012)
    top = r.y
    r.fig.add_artist(
        Rectangle((_LEFT, top - 0.082), _RIGHT - _LEFT, 0.082, transform=r.fig.transFigure,
                  facecolor="#eef3f8", edgecolor="none")
    )
    r.fig.add_artist(
        Rectangle((_LEFT, top - 0.082), 0.008, 0.082, transform=r.fig.transFigure,
                  facecolor=_NAVY, edgecolor="none")
    )
    for x, label, value in (
        (_LEFT + 0.03, "Predicted class", predicted_class),
        (0.60, "Model confidence", f"{confidence_pct:.2f}%"),
    ):
        r.fig.text(x, top - 0.014, label, fontsize=9.5, color=_MUTED, va="top")
        r.fig.text(x, top - 0.034, value, fontsize=24, color=_NAVY, weight="bold", va="top")
    r.y = top - 0.1
    rows = [
        ("Top-3 probabilities", top3_str),
        ("Dataset rows", f"window starting at row {meta.get('row_start', 'n/a')}"),
        ("SHAP", f"Kernel SHAP, {meta.get('shap_nsamples', 'n/a')} samples, "
                 f"background pool of {meta.get('background_pool', 'n/a')} windows"),
        ("Narrative written by", meta.get("narrative_source", "Gemini")),
        ("Generated", generated),
    ]
    for label, value in rows:
        r.fig.text(_LEFT, r.y, label, fontsize=9.5, color=_MUTED, va="top")
        r.fig.text(0.30, r.y, str(value), fontsize=9.5, color=_INK, va="top", parse_math=False)
        r.y -= 0.018
    r.space(0.015)


def _shap_chart(r: _Report, shap_features):
    n = len(shap_features)
    height = 0.021 * n
    r.heading("Which features drove the prediction", keep=height + 0.14)
    r.text(
        "Mean signed SHAP value per feature over the 10 time steps. Values to the right raise the "
        "probability of the predicted class, values to the left lower it.",
        size=9.5, color=_MUTED, width=100,
    )
    r.space(0.008)
    ax = r.fig.add_axes([0.27, r.y - height, 0.52, height])
    values = [f["mean_signed_shap"] for f in shap_features]
    ax.barh(range(n), values, height=0.6, color=[_UP if v >= 0 else _DOWN for v in values])
    ax.axvline(0, color=_MUTED, linewidth=0.8)
    limit = max((abs(v) for v in values), default=0) or 1.0
    ax.set_xlim(-limit * 1.05 if min(values, default=0) < 0 else 0, limit * 1.05)
    ax.set_ylim(n - 0.5, -0.5)
    ax.set_yticks(range(n), [f["feature"] for f in shap_features], fontsize=9.5, color=_INK)
    ax.set_xticks([])
    ax.tick_params(length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    for i, v in enumerate(values):
        ax.text(1.03, i, f"{v:+.5f}", transform=ax.get_yaxis_transform(), fontsize=9.5,
                color=_INK, va="center")
    r.y -= height + 0.025


def write_incident_pdf(
    output_path: Path,
    predicted_class: str,
    confidence_pct: float,
    top3_str: str,
    shap_features: list,
    llm_narrative: str,
    rag_context: str,
    meta: dict,
):
    """Summary and SHAP chart first, then the narrative, then the retrieved reference knowledge."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    generated = datetime.now().strftime("%Y-%m-%d %H:%M")

    with PdfPages(output_path) as pdf:
        r = _Report(pdf, "RAG Explainability System for IoT Intrusion Detection")
        _summary(r, predicted_class, confidence_pct, top3_str, meta, generated)
        _shap_chart(r, shap_features)

        r.heading("Explanation")
        for paragraph in re.split(r"\n\s*\n|\n(?=\s*[•\-\d])", llm_narrative or "(No narrative.)"):
            r.text(" ".join(paragraph.split()))
            r.space(0.007)
        r.space(0.012)

        context = rag_context
        truncated = 0 < RAG_PDF_CONTEXT_MAX_CHARS < len(context)
        if truncated:
            context = context[:RAG_PDF_CONTEXT_MAX_CHARS].rstrip()
        r.heading("Reference knowledge retrieved (RAG)", keep=0.14)
        for rank, chunk_id, section, body in _parse_chunks(context):
            if rank:
                r.need(0.07)
                r.text(f"{rank}. {section}", weight="bold", width=80)
                r.text(chunk_id, size=8, color=_MUTED, width=110)
            body, _, sources = body.partition("\nSources:\n")
            r.text(body, size=9, width=102)
            for source in sources.splitlines():
                r.text("Source: " + source.lstrip("- "), size=7.5, color=_MUTED, width=122)
            r.space(0.012)
        if truncated:
            r.text("Shortened for this report; the full text was given to the LLM.", size=9, color=_MUTED)

        r.need(0.06)
        r.rule(r.y)
        r.space(0.01)
        r.text(
            "The model saw flow features only, no dataset label. SHAP values are approximate and describe "
            "the model, not the cause of the traffic. Check the incident before blocking traffic.",
            size=9, color=_MUTED, width=102,
        )
        r.close_page()


def incident_pdf_path(out_dir: Path, incident_idx: int, predicted_class: str) -> Path:
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe = _safe_filename_token(predicted_class)
    return out_dir / f"incident_{incident_idx:03d}_{safe}_{stamp}.pdf"
