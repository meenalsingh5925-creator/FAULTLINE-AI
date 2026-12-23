
from __future__ import annotations

import os
import re
from pathlib import Path
from datetime import datetime
from typing import Any

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ============================================================================
# FAULTLINE AI
# Autonomous Software Reliability Engineering & Root Cause Investigation
# Research Dashboard | FRONTIER//26
# ============================================================================

st.set_page_config(
    page_title="FAULTLINE AI | Reliability Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

APP_DIR = Path(__file__).resolve().parent
SKIP_DIRS = {
    ".git", ".venv", "venv", "__pycache__",
    ".streamlit", "node_modules", "site-packages"
}
SUPPORTED = {".csv", ".parquet"}
MAX_PREVIEW_ROWS = 5000
MAX_FILE_BYTES_FOR_FULL_CSV = 35 * 1024 * 1024

# Previously reported exploratory benchmark results.
# These are not recalculated or independently validated here.
EXPLORATORY_RESULTS = pd.DataFrame([
    {
        "Configuration": "Metrics only",
        "Top-1 accuracy": 14.44,
        "Top-3 accuracy": 50.00,
        "MRR": 0.395,
        "Mean ground-truth rank": 3.844,
    },
    {
        "Configuration": "Metrics + logs",
        "Top-1 accuracy": 13.33,
        "Top-3 accuracy": 37.78,
        "MRR": 0.345,
        "Mean ground-truth rank": 4.589,
    },
    {
        "Configuration": "All channels",
        "Top-1 accuracy": 3.33,
        "Top-3 accuracy": 26.67,
        "MRR": 0.252,
        "Mean ground-truth rank": 5.267,
    },
])


# ============================================================================
# DESIGN SYSTEM
# ============================================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080d17;
    --panel: #101a2a;
    --line: #23334a;
    --text: #e8f0fa;
    --muted: #91a3bb;
    --cyan: #55d6e8;
    --lime: #b9f27c;
    --violet: #a99bff;
}

html, body, [class*="css"] {
    font-family: 'Manrope', sans-serif;
}

.stApp {
    background:
        radial-gradient(
            circle at 78% 0%,
            #14243b 0%,
            #080d17 43%,
            #070b13 100%
        );
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(8,13,23,.86);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#0d1727,#080e19);
    border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] * {
    color: var(--text);
}

h1, h2, h3 {
    color: var(--text) !important;
    letter-spacing: -.035em;
}

p, li, label {
    color: #c6d3e3;
}

.hero {
    padding: 30px 32px;
    border: 1px solid #28415b;
    border-radius: 20px;
    background: linear-gradient(
        120deg,
        rgba(21,43,65,.94),
        rgba(13,22,38,.96)
    );
    box-shadow: 0 18px 60px rgba(0,0,0,.20);
    margin: 4px 0 24px 0;
}

.eyebrow {
    font-family: 'DM Mono', monospace;
    color: var(--cyan);
    font-size: 11px;
    letter-spacing: .18em;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.hero h1 {
    font-size: clamp(32px,4vw,52px);
    line-height: 1.05;
    margin: 0 0 12px 0;
    font-weight: 800;
}

.hero p {
    color: #b8c8da;
    max-width: 850px;
    margin: 0;
    font-size: 15px;
    line-height: 1.75;
}

.metric-card {
    background: linear-gradient(145deg,#142238,#0d1726);
    border: 1px solid #263b54;
    border-radius: 15px;
    padding: 18px 19px;
    min-height: 112px;
}

.metric-label {
    color: #94a9c2;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: .12em;
    text-transform: uppercase;
}

.metric-value {
    color: #f1f7ff;
    font-size: 29px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-note {
    color: #8da2bb;
    font-size: 11px;
    margin-top: 3px;
}

.section-kicker {
    color: var(--cyan);
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: .16em;
    text-transform: uppercase;
    margin: 22px 0 8px;
}

.info-panel {
    border: 1px solid #263b54;
    background: #0d1726;
    border-radius: 14px;
    padding: 17px 19px;
    margin: 8px 0 14px;
}

.info-panel p {
    margin: 5px 0;
    color: #b9c9da;
    line-height: 1.65;
    font-size: 13px;
}

.tag {
    display: inline-block;
    border: 1px solid #31516a;
    border-radius: 999px;
    padding: 4px 9px;
    color: #8ce5ee;
    font: 10px 'DM Mono', monospace;
    letter-spacing: .05em;
    margin: 3px 5px 3px 0;
}

.muted {
    color: #91a3bb;
    font-size: 12px;
}

div[data-testid="stMetric"] {
    background: #101a2a;
    border: 1px solid #263b54;
    padding: 13px 15px;
    border-radius: 13px;
}

div[data-testid="stMetricLabel"] {
    color: #9bb0c7;
}

div[data-testid="stMetricValue"] {
    color: #f2f7ff;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    background: #101a2a !important;
    border-color: #344a63 !important;
    color: #f0f6ff !important;
}

input, textarea {
    color: #f0f6ff !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #263b54;
    border-radius: 12px;
    overflow: hidden;
}

.stButton button {
    background: linear-gradient(90deg,#17485a,#176071);
    color: #f4fbff;
    border: 1px solid #3c8293;
    border-radius: 9px;
}

.stButton button:hover {
    border-color: #78e7f0;
    color: white;
}

hr {
    border-color: #24364c;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ============================================================================
# DATA DISCOVERY
# ============================================================================

def candidate_roots() -> list[Path]:

    candidates = [
        APP_DIR / "FAULTLINE_DATA" / "processed",
        APP_DIR / "FAULTLINE_DATA",
        APP_DIR / "data" / "processed",
        APP_DIR / "data",
        APP_DIR,
        Path("/content/FAULTLINE_DATA/processed"),
        Path("/content/FAULTLINE_DATA"),
    ]

    unique = []
    seen = set()

    for path in candidates:

        try:
            key = str(path.resolve())
        except Exception:
            key = str(path)

        if key not in seen and path.exists() and path.is_dir():
            seen.add(key)
            unique.append(path)

    return unique


def discover_files() -> list[dict[str, Any]]:

    found = {}

    for root in candidate_roots():

        try:

            for current, dirs, filenames in os.walk(root):

                dirs[:] = [
                    d for d in dirs
                    if d not in SKIP_DIRS
                ]

                current_path = Path(current)

                try:
                    depth = len(current_path.relative_to(root).parts)
                except Exception:
                    depth = 0

                if depth > 7:
                    dirs[:] = []
                    continue

                for filename in filenames:

                    path = current_path / filename

                    if path.suffix.lower() not in SUPPORTED:
                        continue

                    try:

                        resolved = path.resolve()
                        stat = resolved.stat()
                        key = str(resolved)

                        found[key] = {
                            "path": resolved,
                            "name": resolved.name,
                            "relative": (
                                str(resolved.relative_to(APP_DIR))
                                if resolved.is_relative_to(APP_DIR)
                                else str(resolved)
                            ),
                            "extension": resolved.suffix.lower(),
                            "bytes": stat.st_size,
                            "modified": datetime.fromtimestamp(
                                stat.st_mtime
                            ),
                        }

                    except Exception:
                        continue

        except Exception:
            continue

    return sorted(
        found.values(),
        key=lambda x: (
            x["name"].lower(),
            x["relative"].lower()
        )
    )


@st.cache_data(show_spinner=False, ttl=300)
def load_preview(
    path_string: str,
    extension: str,
    file_size: int
):

    path = Path(path_string)

    try:

        if extension == ".csv":

            frame = pd.read_csv(
                path,
                nrows=MAX_PREVIEW_ROWS,
                low_memory=False,
                on_bad_lines="skip",
                encoding_errors="replace",
            )

            if (
                file_size > MAX_FILE_BYTES_FOR_FULL_CSV
                or len(frame) >= MAX_PREVIEW_ROWS
            ):
                note = (
                    f"CSV preview limited to the first "
                    f"{len(frame):,} rows."
                )
            else:
                note = "CSV loaded for inspection."

            return frame, note, None

        if extension == ".parquet":

            import pyarrow.parquet as pq

            parquet_file = pq.ParquetFile(path)

            batches = parquet_file.iter_batches(
                batch_size=MAX_PREVIEW_ROWS
            )

            first = next(iter(batches), None)

            frame = (
                first.to_pandas()
                if first is not None
                else pd.DataFrame()
            )

            total = (
                parquet_file.metadata.num_rows
                if parquet_file.metadata
                else None
            )

            note = (
                f"Parquet preview: {len(frame):,} rows shown"
                + (
                    f" of {total:,}."
                    if total is not None
                    else "."
                )
            )

            return frame, note, total

        return None, "Unsupported file type.", None

    except Exception as exc:

        return (
            None,
            f"Could not read artifact: {type(exc).__name__}: {exc}",
            None,
        )


def human_size(size: int) -> str:

    value = float(size)

    for unit in ("B", "KB", "MB", "GB"):

        if value < 1024 or unit == "GB":
            return f"{value:.1f} {unit}"

        value /= 1024

    return f"{value:.1f} GB"


def safe_name(value: str) -> str:

    return re.sub(
        r"[^a-z0-9]+",
        " ",
        str(value).lower()
    ).strip()


def find_column(
    columns: list[str],
    patterns: list[str]
) -> str | None:

    normalized = {
        column: safe_name(column)
        for column in columns
    }

    for pattern in patterns:

        p = safe_name(pattern)

        for column, norm in normalized.items():

            if norm == p:
                return column

    for pattern in patterns:

        p = safe_name(pattern)

        for column, norm in normalized.items():

            if p in norm:
                return column

    return None


def numeric_columns(df: pd.DataFrame) -> list[str]:

    cols = []

    for col in df.columns:

        if pd.api.types.is_numeric_dtype(df[col]):
            cols.append(str(col))

        elif df[col].dtype == object:

            converted = pd.to_numeric(
                df[col],
                errors="coerce"
            )

            if converted.notna().sum() >= max(
                3,
                int(len(df) * 0.65)
            ):
                cols.append(str(col))

    return cols


def categorical_columns(df: pd.DataFrame) -> list[str]:

    return [
        str(c)
        for c in df.columns
        if (
            not pd.api.types.is_numeric_dtype(df[c])
            and df[c].nunique(dropna=True) <= 100
        )
    ]


def show_metric(
    label: str,
    value: str,
    note: str = ""
):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_header(
    kicker: str,
    title: str,
    description: str
):

    st.markdown(
        f'<div class="section-kicker">{kicker}</div>',
        unsafe_allow_html=True,
    )

    st.header(title)

    st.markdown(
        f'<p class="muted">{description}</p>',
        unsafe_allow_html=True,
    )


def artifact_label(item: dict[str, Any]) -> str:

    return (
        f"{item['name']}  ·  "
        f"{human_size(item['bytes'])}"
    )


# ============================================================================
# ARTIFACT PICKER AND DISPLAY
# ============================================================================

def artifact_picker(
    key: str,
    keywords: list[str] | None = None
):

    if not files:

        st.warning(
            "No supported CSV or Parquet files were found "
            "in the repository."
        )

        return None

    options = files

    if keywords:

        matches = [
            f for f in files
            if any(
                k.lower() in f["name"].lower()
                for k in keywords
            )
        ]

        if matches:
            options = matches

    selected = st.selectbox(
        "Select an artifact",
        options,
        format_func=artifact_label,
        key=key,
    )

    return selected


def display_artifact(
    item: dict[str, Any],
    key_prefix: str,
    allow_chart: bool = True
):

    df, note, total_rows = load_preview(
        str(item["path"]),
        item["extension"],
        item["bytes"],
    )

    st.caption(
        f"{item['relative']}  ·  "
        f"{human_size(item['bytes'])}  ·  {note}"
    )

    if total_rows is not None:
        st.caption(
            f"Reported total rows: {total_rows:,}"
        )

    if df is None:

        st.error(note)
        return None

    st.markdown(
        f"**Preview:** {len(df):,} rows × "
        f"{len(df.columns):,} columns"
    )

    if df.empty:

        st.info("This artifact contains no preview rows.")
        return df

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )

    if allow_chart and len(df) >= 2:

        with st.expander(
            "Build a chart from this artifact"
        ):

            nums = numeric_columns(df)
            cats = categorical_columns(df)

            if nums:

                chart_type = st.selectbox(
                    "Chart type",
                    ["Bar", "Line", "Scatter", "Histogram"],
                    key=f"{key_prefix}_type",
                )

                x_default = (
                    cats[0]
                    if cats
                    else nums[0]
                )

                x_options = list(df.columns)

                x_col = st.selectbox(
                    "X / category column",
                    x_options,
                    index=(
                        x_options.index(x_default)
                        if x_default in x_options
                        else 0
                    ),
                    key=f"{key_prefix}_x",
                )

                y_col = None

                if chart_type != "Histogram":

                    y_col = st.selectbox(
                        "Numeric Y column",
                        nums,
                        key=f"{key_prefix}_y",
                    )

                color_options = ["(none)"] + cats

                color_col = st.selectbox(
                    "Color grouping",
                    color_options,
                    key=f"{key_prefix}_color",
                )

                try:

                    if chart_type == "Histogram":

                        fig = px.histogram(
                            df,
                            x=x_col,
                            color=(
                                None
                                if color_col == "(none)"
                                else color_col
                            ),
                        )

                    elif chart_type == "Bar":

                        fig = px.bar(
                            df,
                            x=x_col,
                            y=y_col,
                            color=(
                                None
                                if color_col == "(none)"
                                else color_col
                            ),
                        )

                    elif chart_type == "Line":

                        fig = px.line(
                            df,
                            x=x_col,
                            y=y_col,
                            color=(
                                None
                                if color_col == "(none)"
                                else color_col
                            ),
                        )

                    else:

                        fig = px.scatter(
                            df,
                            x=x_col,
                            y=y_col,
                            color=(
                                None
                                if color_col == "(none)"
                                else color_col
                            ),
                        )

                    fig.update_layout(
                        template="plotly_dark",
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True,
                    )

                except Exception as exc:

                    st.warning(
                        "Chart could not be generated "
                        f"from these columns: {exc}"
                    )

            else:

                st.info(
                    "No numeric columns were detected "
                    "for charting. The table remains "
                    "available for inspection."
                )

    return df


# ============================================================================
# APP SHELL
# ============================================================================

files = discover_files()

PAGE_COPY = {

    "Command Center": (
        "RELIABILITY OPERATIONS / OVERVIEW",
        "Understand failures.",
        "Trace the evidence.",
        "FAULTLINE AI is a research-oriented reliability "
        "investigation platform combining telemetry inspection, "
        "anomaly evidence, distributed trace forensics and "
        "benchmark-driven root-cause evaluation."
    ),

    "Incident Investigation": (
        "INVESTIGATION / INCIDENT WORKSPACE",
        "Investigate the incident.",
        "Follow the evidence.",
        "Explore incident-level artifacts and inspect the "
        "records behind candidate root causes without "
        "assuming a fixed dataset schema."
    ),

    "Telemetry Intelligence": (
        "OBSERVABILITY / SIGNAL ANALYSIS",
        "Read the signals.",
        "Question the anomalies.",
        "Inspect metric, log and other telemetry artifacts "
        "using their actual available columns."
    ),

    "Root Cause Analysis": (
        "RCA / CANDIDATE EVIDENCE",
        "Rank the candidates.",
        "Keep the evidence visible.",
        "Review available candidate-ranking and evidence "
        "artifacts. The dashboard does not turn correlation "
        "into causation."
    ),

    "Trace Forensics": (
        "DISTRIBUTED SYSTEMS / TRACE EVIDENCE",
        "Follow the trace.",
        "Understand the dependency.",
        "Inspect span-level, operation-level, parent-child "
        "and temporal trace artifacts when they are present."
    ),

    "Benchmark & Research": (
        "EVALUATION / RESEARCH WORKBENCH",
        "Measure the method.",
        "Report what the data says.",
        "Review the reported exploratory benchmark and "
        "the research questions that remain to be tested."
    ),

    "System Architecture": (
        "SYSTEM DESIGN / PIPELINE MAP",
        "From telemetry to evidence.",
        "From evidence to investigation.",
        "A transparent view of the FAULTLINE AI research "
        "workflow and its evaluation boundaries."
    ),

    "Artifact Registry": (
        "DATA GOVERNANCE / ARTIFACT INDEX",
        "Every artifact matters.",
        "Every schema is inspectable.",
        "Discover available CSV and Parquet artifacts, "
        "their sizes and their readable schemas."
    ),
}


with st.sidebar:

    st.markdown(
        "<div class='eyebrow'>FRONTIER//26 · RESEARCH SYSTEM</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        "<h2 style='margin:0;font-size:25px'>"
        "◈ FAULTLINE "
        "<span style='color:#55d6e8'>AI</span>"
        "</h2>",
        unsafe_allow_html=True,
    )

    st.caption("SOFTWARE RELIABILITY INTELLIGENCE")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Command Center",
            "Incident Investigation",
            "Telemetry Intelligence",
            "Root Cause Analysis",
            "Trace Forensics",
            "Benchmark & Research",
            "System Architecture",
            "Artifact Registry",
        ],
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown("**DATA ENVIRONMENT**")

    st.markdown(
        f"<span class='tag'>{len(files)} ARTIFACTS DISCOVERED</span>",
        unsafe_allow_html=True,
    )

    st.caption(
        "Discovery is automatic. Individual files "
        "are read only when selected."
    )

    with st.expander("Detected search locations"):

        for root in candidate_roots():
            st.code(str(root), language=None)

        if not candidate_roots():
            st.write("No standard data folder found.")


kicker, headline1, headline2, description = PAGE_COPY[page]

st.markdown(
    f"""
    <div class="hero">
        <div class="eyebrow">{kicker}</div>
        <h1>
            {headline1}<br>
            <span style="color:#55d6e8">
                {headline2}
            </span>
        </h1>
        <p>{description}</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================================
# PAGE 1 — COMMAND CENTER
# ============================================================================

if page == "Command Center":

    st.markdown(
        "<div class='section-kicker'>LIVE DATA INVENTORY</div>",
        unsafe_allow_html=True,
    )

    cols = st.columns(4)

    with cols[0]:
        show_metric(
            "Discovered artifacts",
            f"{len(files):,}",
            "CSV + Parquet",
        )

    with cols[1]:
        show_metric(
            "Benchmark incidents",
            "90",
            "RE2-OB · reported dataset context",
        )

    with cols[2]:
        show_metric(
            "Services",
            "7",
            "Reported trace audit coverage",
        )

    with cols[3]:
        show_metric(
            "Trace operations",
            "25",
            "Reported operation audit coverage",
        )

    st.markdown(
        "<div class='section-kicker'>RESEARCH SIGNAL</div>",
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.25, 1])

    with left:

        st.subheader("Exploratory RCA comparison")

        plot_df = EXPLORATORY_RESULTS.melt(
            id_vars="Configuration",
            value_vars=[
                "Top-1 accuracy",
                "Top-3 accuracy",
            ],
            var_name="Metric",
            value_name="Percent",
        )

        fig = px.bar(
            plot_df,
            x="Configuration",
            y="Percent",
            color="Metric",
            barmode="group",
            text_auto=".2f",
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=10, r=10, t=20, b=10),
            legend_title_text="",
            yaxis_title="Percent",
            xaxis_title="",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        st.subheader("Important interpretation")

        st.markdown("""
        <div class="info-panel">
            <span class="tag">EXPLORATORY RESULT</span>
            <p>
                <b>Metrics-only performed better</b>
                than the reported metrics + logs and
                all-channel configurations on the supplied
                ranking metrics.
            </p>
            <p>
                This is not evidence that telemetry fusion
                is universally harmful. It is a result from
                the current exploratory evaluation and
                requires grouped validation and further
                diagnosis.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        "<div class='section-kicker'>CURRENT RESEARCH CAVEATS</div>",
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("**01 / Generalization**")
        st.caption(
            "Grouped validation and test evaluation are "
            "needed before making generalization claims."
        )

    with c2:
        st.markdown("**02 / Label consistency**")
        st.caption(
            "The `frontend` versus `frontendservice` "
            "naming mismatch remains unresolved."
        )

    with c3:
        st.markdown("**03 / Trace anomaly rate**")
        st.caption(
            "The approximately 1% operation anomaly rate "
            "follows the percentile threshold design; "
            "it is not a validated RCA signal by itself."
        )

    st.markdown(
        "<div class='section-kicker'>ARTIFACT DISCOVERY</div>",
        unsafe_allow_html=True,
    )

    if files:

        inv = pd.DataFrame([
            {
                "Artifact": f["name"],
                "Type": f["extension"].replace(".", "").upper(),
                "Size": human_size(f["bytes"]),
                "Location": f["relative"],
            }
            for f in files
        ])

        st.dataframe(
            inv.head(12),
            use_container_width=True,
            hide_index=True,
        )

        if len(files) > 12:
            st.caption(
                f"Showing 12 of {len(files)} artifacts. "
                "Open Artifact Registry for the full inventory."
            )

    else:

        st.warning(
            "No CSV or Parquet artifacts were discovered. "
            "The dashboard is running, but data-dependent "
            "sections need the research files in the repository."
        )

        st.code(
            "FAULTLINE-AI/\n"
            "├── app.py\n"
            "├── requirements.txt\n"
            "└── FAULTLINE_DATA/\n"
            "    └── processed/\n"
            "        ├── your_artifacts.csv\n"
            "        └── your_artifacts.parquet",
            language="text",
        )


# ============================================================================
# PAGE 2 — INCIDENT INVESTIGATION
# ============================================================================

elif page == "Incident Investigation":

    section_header(
        "CASE FILES / RECORD INSPECTION",
        "Incident artifact explorer",
        "Select an incident-related file. Filters appear "
        "only when a matching column is detected.",
    )

    item = artifact_picker(
        "incident_file",
        [
            "incident",
            "failure",
            "case",
            "evaluation",
            "result",
            "ranking",
        ],
    )

    if item:

        df = display_artifact(
            item,
            "incident",
        )

        if df is not None and not df.empty:

            id_col = find_column(
                list(df.columns),
                [
                    "incident_id",
                    "incident",
                    "case_id",
                    "trace_id",
                ],
            )

            if id_col:

                values = sorted(
                    df[id_col]
                    .dropna()
                    .astype(str)
                    .unique()
                    .tolist()
                )

                if values:

                    chosen = st.selectbox(
                        f"Filter by {id_col}",
                        ["All incidents"] + values,
                        key="incident_filter",
                    )

                    if chosen != "All incidents":

                        filtered = df[
                            df[id_col].astype(str) == chosen
                        ]

                        st.subheader(
                            "Filtered incident records"
                        )

                        st.dataframe(
                            filtered,
                            use_container_width=True,
                            hide_index=True,
                        )

            else:

                st.info(
                    "No obvious incident or trace identifier "
                    "column was detected. Use the table and "
                    "chart explorer to inspect the available schema."
                )


# ============================================================================
# PAGE 3 — TELEMETRY INTELLIGENCE
# ============================================================================

elif page == "Telemetry Intelligence":

    section_header(
        "OBSERVABILITY / SIGNALS",
        "Telemetry intelligence",
        "Explore available metric, log, anomaly and "
        "service-level datasets. No signal type is "
        "assumed from the filename alone.",
    )

    item = artifact_picker(
        "telemetry_file",
        [
            "metric",
            "log",
            "anomal",
            "signal",
            "service",
            "window",
        ],
    )

    if item:

        df = display_artifact(
            item,
            "telemetry",
        )

        if df is not None and not df.empty:

            nums = numeric_columns(df)

            st.subheader("Detected schema")

            schema = pd.DataFrame([
                {
                    "Column": str(c),
                    "Detected type": str(df[c].dtype),
                    "Non-null": int(df[c].notna().sum()),
                    "Unique values": int(
                        df[c].nunique(dropna=True)
                    ),
                }
                for c in df.columns
            ])

            st.dataframe(
                schema,
                use_container_width=True,
                hide_index=True,
            )

            if nums:

                selected_num = st.selectbox(
                    "Numeric field for distribution",
                    nums,
                    key="telemetry_num",
                )

                values = pd.to_numeric(
                    df[selected_num],
                    errors="coerce",
                ).dropna()

                if not values.empty:

                    fig = px.histogram(
                        values,
                        x=selected_num,
                        nbins=35,
                        title=f"Distribution · {selected_num}",
                    )

                    fig.update_layout(
                        template="plotly_dark",
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True,
                    )

            else:

                st.info(
                    "No numeric fields were detected in this preview."
                )


# ============================================================================
# PAGE 4 — ROOT CAUSE ANALYSIS
# ============================================================================

elif page == "Root Cause Analysis":

    section_header(
        "RCA / EVIDENCE REVIEW",
        "Root-cause candidate analysis",
        "Review candidate rankings, scores and supporting "
        "evidence where available. A ranking is not a causal proof.",
    )

    item = artifact_picker(
        "rca_file",
        [
            "root_cause",
            "ranking",
            "candidate",
            "evidence",
            "fusion",
            "explanation",
            "graph",
        ],
    )

    if item:

        df = display_artifact(
            item,
            "rca",
        )

        if df is not None and not df.empty:

            st.subheader("Candidate field detection")

            service_col = find_column(
                list(df.columns),
                [
                    "service",
                    "candidate_service",
                    "ground_truth_service",
                    "suspected_service",
                ],
            )

            rank_col = find_column(
                list(df.columns),
                [
                    "rank",
                    "candidate_rank",
                    "gt_rank",
                    "ground_truth_rank",
                ],
            )

            score_col = find_column(
                list(df.columns),
                [
                    "score",
                    "ranking_score",
                    "combined_score",
                    "confidence",
                    "mrr",
                ],
            )

            detected = pd.DataFrame([
                {
                    "Role": "Service / candidate",
                    "Column": service_col or "Not detected",
                },
                {
                    "Role": "Rank",
                    "Column": rank_col or "Not detected",
                },
                {
                    "Role": "Score",
                    "Column": score_col or "Not detected",
                },
            ])

            st.dataframe(
                detected,
                use_container_width=True,
                hide_index=True,
            )

            if service_col and score_col:

                work = df[
                    [service_col, score_col]
                    + ([rank_col] if rank_col else [])
                ].copy()

                work[score_col] = pd.to_numeric(
                    work[score_col],
                    errors="coerce",
                )

                work = work.dropna(
                    subset=[score_col]
                )

                if not work.empty:

                    fig = px.bar(
                        work.head(40),
                        x=service_col,
                        y=score_col,
                        color=rank_col if rank_col else None,
                        title="Available candidate scores (first 40 rows)",
                    )

                    fig.update_layout(
                        template="plotly_dark",
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True,
                    )

            st.markdown("""
            <div class="info-panel">
                <p>
                    <b>Interpretation guardrail:</b>
                    correlation, anomaly scores, dependency
                    edges and generated explanations are
                    evidence sources. They do not establish
                    causality without appropriate validation.
                </p>
            </div>
            """, unsafe_allow_html=True)


# ============================================================================
# PAGE 5 — TRACE FORENSICS
# ============================================================================

elif page == "Trace Forensics":

    section_header(
        "DISTRIBUTED TRACING / FORENSICS",
        "Trace forensics",
        "Inspect trace spans, operation-level audits, "
        "temporal summaries and parent-child evidence "
        "when present.",
    )

    item = artifact_picker(
        "trace_file",
        [
            "trace",
            "span",
            "parent",
            "child",
            "operation",
            "temporal",
            "dependency",
        ],
    )

    if item:

        df = display_artifact(
            item,
            "trace",
        )

        if df is not None and not df.empty:

            columns = list(df.columns)

            st.subheader("Trace field detection")

            fields = [
                (
                    "Trace identifier",
                    find_column(
                        columns,
                        ["trace_id", "traceid"],
                    ),
                ),
                (
                    "Span identifier",
                    find_column(
                        columns,
                        ["span_id", "spanid"],
                    ),
                ),
                (
                    "Parent span",
                    find_column(
                        columns,
                        [
                            "parent_span_id",
                            "parent_id",
                            "parentspanid",
                        ],
                    ),
                ),
                (
                    "Service",
                    find_column(
                        columns,
                        ["service", "service_name"],
                    ),
                ),
                (
                    "Operation",
                    find_column(
                        columns,
                        ["operation", "operation_name"],
                    ),
                ),
                (
                    "Timestamp",
                    find_column(
                        columns,
                        [
                            "timestamp",
                            "start_time",
                            "time",
                        ],
                    ),
                ),
                (
                    "Duration",
                    find_column(
                        columns,
                        [
                            "duration",
                            "duration_ms",
                            "latency",
                        ],
                    ),
                ),
            ]

            st.dataframe(
                pd.DataFrame(
                    fields,
                    columns=[
                        "Trace concept",
                        "Detected column",
                    ],
                ),
                use_container_width=True,
                hide_index=True,
            )

            duration_col = dict(fields).get("Duration")

            if duration_col:

                duration = pd.to_numeric(
                    df[duration_col],
                    errors="coerce",
                ).dropna()

                if not duration.empty:

                    fig = px.histogram(
                        duration,
                        x=duration_col,
                        nbins=40,
                        title="Span / operation duration distribution",
                    )

                    fig.update_layout(
                        template="plotly_dark",
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True,
                    )

            st.caption(
                "Trace relationships are displayed only "
                "when the corresponding identifier fields "
                "exist in the selected artifact."
            )


# ============================================================================
# PAGE 6 — BENCHMARK & RESEARCH
# ============================================================================

elif page == "Benchmark & Research":

    section_header(
        "EVALUATION / EXPERIMENTAL RECORD",
        "Benchmark & research",
        "Reported exploratory evaluation metrics and "
        "the next validation requirements.",
    )

    st.markdown(
        "<span class='tag'>REPORTED EXPLORATORY BASELINE</span> "
        "<span class='tag'>NOT GROUP-VALIDATED</span>",
        unsafe_allow_html=True,
    )

    st.subheader("Root-cause ranking comparison")

    st.dataframe(
        EXPLORATORY_RESULTS,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Top-1 accuracy": st.column_config.NumberColumn(
                format="%.2f%%"
            ),
            "Top-3 accuracy": st.column_config.NumberColumn(
                format="%.2f%%"
            ),
            "MRR": st.column_config.NumberColumn(
                format="%.3f"
            ),
            "Mean ground-truth rank": st.column_config.NumberColumn(
                format="%.3f"
            ),
        },
    )

    fig = go.Figure()

    for metric in [
        "Top-1 accuracy",
        "Top-3 accuracy",
    ]:

        fig.add_trace(
            go.Bar(
                name=metric,
                x=EXPLORATORY_RESULTS["Configuration"],
                y=EXPLORATORY_RESULTS[metric],
            )
        )

    fig.update_layout(
        barmode="group",
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis_title="Accuracy (%)",
        xaxis_title="",
        legend_title_text="",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.markdown("""
    <div class="info-panel">
        <b>What the current comparison says</b>
        <p>
            Metrics-only: Top-1 14.44%, Top-3 50.00%,
            MRR 0.395, mean ground-truth rank 3.844.
        </p>
        <p>
            Metrics + logs: Top-1 13.33%, Top-3 37.78%,
            MRR 0.345, mean ground-truth rank 4.589.
        </p>
        <p>
            All channels: Top-1 3.33%, Top-3 26.67%,
            MRR 0.252, mean ground-truth rank 5.267.
        </p>
        <p>
            The full-channel configuration did not
            outperform metrics-only in these reported
            exploratory results. The cause of this outcome
            is not established by the comparison alone.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Research questions")

    research_questions = [
        (
            "RQ1",
            "Does multi-source telemetry improve root-cause "
            "localization compared with metrics-only baselines?",
        ),
        (
            "RQ2",
            "Does service-dependency graph evidence improve "
            "candidate ranking compared with correlation-only approaches?",
        ),
        (
            "RQ3",
            "Does retrieval-grounded agent orchestration "
            "reduce unsupported recommendations?",
        ),
    ]

    for code, question in research_questions:

        st.markdown(
            f"**{code}**  {question}"
        )

    st.subheader("Validation work still required")

    st.markdown("""
    - Perform grouped validation and a held-out test
      evaluation to assess generalization.
    - Resolve or explicitly normalize the
      `frontend` / `frontendservice` service-label mismatch.
    - Audit class balance, incident grouping and leakage
      risks across splits.
    - Compare metrics-only, metrics + logs and all-channel
      variants under the same split protocol.
    - Evaluate dependency-graph contribution with a
      controlled ablation.
    - Evaluate retrieval-grounded recommendations for
      faithfulness and unsupported claims.
    - Treat the approximately 1% operation anomaly rate
      as a threshold-design outcome until independently validated.
    """)


# ============================================================================
# PAGE 7 — SYSTEM ARCHITECTURE
# ============================================================================

elif page == "System Architecture":

    section_header(
        "SYSTEM DESIGN / RESEARCH PIPELINE",
        "System architecture",
        "The conceptual pipeline represented by the "
        "current FAULTLINE AI research workflow.",
    )

    stages = [
        (
            "01",
            "Telemetry ingestion",
            "Metrics · logs · distributed traces",
            "#55d6e8",
        ),
        (
            "02",
            "Signal processing",
            "Cleaning · normalization · anomaly evidence",
            "#a99bff",
        ),
        (
            "03",
            "Service-level evidence",
            "Service features · operations · dependencies",
            "#b9f27c",
        ),
        (
            "04",
            "Candidate ranking",
            "Correlation · multi-signal ranking · graph evidence",
            "#ffc878",
        ),
        (
            "05",
            "Evidence-grounded investigation",
            "Trace context · retrieved evidence · explanations",
            "#55d6e8",
        ),
        (
            "06",
            "Benchmark evaluation",
            "Top-k · MRR · grouped validation · ablations",
            "#a99bff",
        ),
    ]

    for number, title, detail, accent in stages:

        st.markdown(
            f"""
            <div class="info-panel"
                 style="display:flex;gap:18px;align-items:center">

                <div style="
                    font:500 17px DM Mono,monospace;
                    color:{accent};
                    min-width:35px
                ">
                    {number}
                </div>

                <div>
                    <div style="
                        font-size:17px;
                        font-weight:800;
                        color:#edf5ff
                    ">
                        {title}
                    </div>
                    <p>{detail}</p>
                </div>

            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader("Research integrity boundaries")

    st.markdown("""
    - **Detection is not diagnosis:** an anomaly indicates
      unusual behavior under a detector, not necessarily
      the root cause.
    - **Correlation is not causation:** service relationships
      and temporal proximity provide evidence, not causal proof.
    - **Ranking is not calibrated probability:** candidate
      scores should not be described as probabilities unless
      calibrated and evaluated.
    - **Explanations need evidence:** generated explanations
      should be traceable to retrieved artifacts and validated
      against unsupported claims.
    """)


# ============================================================================
# PAGE 8 — ARTIFACT REGISTRY
# ============================================================================

elif page == "Artifact Registry":

    section_header(
        "DATA GOVERNANCE / FILE INDEX",
        "Artifact registry",
        "Browse every discovered CSV and Parquet file. "
        "Select a file to inspect its preview, schema "
        "and parsing status.",
    )

    if not files:

        st.warning(
            "No CSV or Parquet artifacts discovered."
        )

        st.code(
            "FAULTLINE_DATA/processed/",
            language=None,
        )

    else:

        search_term = st.text_input(
            "Search artifact names or paths",
            placeholder="e.g. trace, metric, ranking, step54",
        )

        filtered = (
            [
                f for f in files
                if search_term.lower()
                in (
                    f["name"] + " " + f["relative"]
                ).lower()
            ]
            if search_term
            else files
        )

        st.markdown(
            f"**{len(filtered):,} artifacts** "
            "match the current view."
        )

        registry = pd.DataFrame([
            {
                "Artifact": f["name"],
                "Format": f["extension"].upper().replace(".", ""),
                "Size": human_size(f["bytes"]),
                "Modified": f["modified"].strftime(
                    "%Y-%m-%d %H:%M"
                ),
                "Path": f["relative"],
            }
            for f in filtered
        ])

        st.dataframe(
            registry,
            use_container_width=True,
            hide_index=True,
        )

        if filtered:

            selected = st.selectbox(
                "Inspect artifact schema",
                filtered,
                format_func=artifact_label,
                key="registry_selected",
            )

            df, note, total = load_preview(
                str(selected["path"]),
                selected["extension"],
                selected["bytes"],
            )

            st.caption(note)

            if total is not None:

                st.caption(
                    f"Total rows reported by reader: {total:,}"
                )

            if df is None:

                st.error(note)

            else:

                schema = pd.DataFrame([
                    {
                        "Column": str(c),
                        "Dtype": str(df[c].dtype),
                        "Non-null rows": int(
                            df[c].notna().sum()
                        ),
                        "Unique values": int(
                            df[c].nunique(dropna=True)
                        ),
                        "Example": (
                            str(df[c].dropna().iloc[0])[:100]
                            if df[c].notna().any()
                            else "—"
                        ),
                    }
                    for c in df.columns
                ])

                st.subheader("Schema profile")

                st.dataframe(
                    schema,
                    use_container_width=True,
                    hide_index=True,
                )

                st.subheader("Data preview")

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True,
                )


# ============================================================================
# FOOTER
# ============================================================================

st.divider()

st.markdown(
    """
    <div style="
        display:flex;
        justify-content:space-between;
        gap:12px;
        flex-wrap:wrap;
        color:#758ba5;
        font:10px DM Mono,monospace;
        letter-spacing:.08em
    ">
        <span>FAULTLINE AI · FRONTIER//26</span>
        <span>
            RESEARCH DASHBOARD · EXPLORATORY EVIDENCE ONLY
        </span>
    </div>
    """,
    unsafe_allow_html=True,
)
