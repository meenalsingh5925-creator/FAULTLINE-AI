# =============================================================================
# FAULTLINE AI | Research Reliability Intelligence Dashboard
# FRONTIER//26 | Evidence-first, research-oriented build
# =============================================================================

from pathlib import Path
import math
import re
import json
import html

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------------------------------------------------

st.set_page_config(
    page_title="FAULTLINE AI | Reliability Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# 2. DESIGN SYSTEM
# -----------------------------------------------------------------------------

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
  --bg:#080d16;
  --surface:#101a2a;
  --surface2:#142238;
  --border:#354d6b;
  --text:#edf4ff;
  --muted:#a9bbd1;
  --cyan:#56d8e8;
  --blue:#6b91ff;
  --purple:#ae91ff;
  --green:#55d6a4;
  --amber:#f4c16b;
  --red:#ff7188;
}

html, body, [class*="css"] {
  font-family:Inter,sans-serif;
}

.stApp {
  background:
    radial-gradient(ellipse at 8% 0%,rgba(50,105,190,.18),transparent 34%),
    radial-gradient(ellipse at 95% 4%,rgba(139,83,204,.15),transparent 30%),
    linear-gradient(135deg,#080d16 0%,#0b1422 55%,#080d16 100%) !important;
  color:var(--text) !important;
}

[data-testid="stHeader"] {
  background:rgba(8,13,22,.88);
}

[data-testid="stSidebar"] {
  background:linear-gradient(180deg,#0c1523,#090f19) !important;
  border-right:1px solid var(--border);
}

[data-testid="stSidebar"] * {
  color:var(--text) !important;
}

[data-testid="stMain"],
[data-testid="stAppViewContainer"] {
  background:transparent !important;
}

.main .block-container {
  max-width:1500px;
  padding-top:1.7rem;
  padding-bottom:3rem;
}

h1,h2,h3,h4 {
  font-family:'Space Grotesk',sans-serif !important;
  color:#f5f8ff !important;
}

p, label, span, li {
  color:inherit;
}

small {
  color:var(--muted);
}

/* HERO */

.hero {
  background:linear-gradient(
    115deg,
    rgba(21,48,78,.98),
    rgba(20,27,51,.98) 60%,
    rgba(39,27,64,.96)
  );
  border:1px solid #456384;
  border-left:4px solid var(--cyan);
  border-radius:20px;
  padding:28px 32px;
  margin:0 0 24px 0;
  box-shadow:0 14px 42px rgba(0,0,0,.28);
  position:relative;
  overflow:hidden;
}

.hero:after {
  content:"";
  position:absolute;
  width:240px;
  height:240px;
  right:-80px;
  top:-120px;
  border:1px solid rgba(86,216,232,.18);
  border-radius:50%;
  box-shadow:
    0 0 0 28px rgba(86,216,232,.025),
    0 0 0 58px rgba(86,216,232,.02);
}

.hero-kicker,.eyebrow,.section-label {
  font-family:'DM Mono',monospace;
  text-transform:uppercase;
  letter-spacing:2px;
  font-size:10px;
  color:var(--cyan) !important;
}

.hero-title {
  font:700 clamp(29px,4vw,45px)/1.12 'Space Grotesk',sans-serif;
  color:#ffffff !important;
  margin-top:10px;
}

.hero-desc {
  color:#d0deef !important;
  max-width:850px;
  line-height:1.7;
  font-size:13px;
  margin-top:12px;
}

/* PAGE HERO */

.page-hero {
  background:linear-gradient(
    115deg,
    #142b45 0%,
    #17223b 58%,
    #282044 100%
  );
  border:1px solid #405b7d;
  border-left:4px solid var(--cyan);
  border-radius:16px;
  padding:20px 24px;
  margin-bottom:22px;
  box-shadow:0 9px 28px rgba(0,0,0,.25);
}

.page-hero .page-title {
  font:700 29px 'Space Grotesk',sans-serif;
  color:#ffffff !important;
}

.page-hero .page-desc {
  color:#d0dced !important;
  font-size:12px;
  margin-top:6px;
  line-height:1.6;
}

/* METRIC CARDS */

.metric-card {
  background:linear-gradient(145deg,#172a43,#101b2c) !important;
  border:1px solid #405b7a !important;
  border-radius:15px;
  padding:17px 19px;
  min-height:112px;
  box-shadow:0 8px 24px rgba(0,0,0,.15);
}

.metric-label {
  color:#c0d1e6 !important;
  font:10px 'DM Mono',monospace;
  letter-spacing:1.3px;
  text-transform:uppercase;
}

.metric-value {
  color:#ffffff !important;
  font:700 28px 'Space Grotesk',sans-serif;
  margin-top:8px;
}

.metric-caption {
  color:#b4c6dd !important;
  font-size:10px;
  margin-top:4px;
}

/* PANELS */

.panel {
  background:linear-gradient(145deg,#17273d,#101a2a) !important;
  border:1px solid #3a526f !important;
  border-radius:15px;
  padding:18px;
  margin-bottom:14px;
  box-shadow:0 7px 20px rgba(0,0,0,.12);
}

.panel-title {
  font:600 16px 'Space Grotesk',sans-serif;
  color:#ffffff !important;
  margin-bottom:7px;
}

.panel-copy {
  color:#c8d7e9 !important;
  font-size:12px;
  line-height:1.65;
}

.status-chip {
  display:inline-block;
  padding:5px 10px;
  border-radius:30px;
  border:1px solid #32876d;
  background:rgba(85,214,164,.12);
  color:#7cf0be !important;
  font:10px 'DM Mono',monospace;
  letter-spacing:1px;
}

.small-muted {
  color:#b3c3d8 !important;
  font-size:11px;
}

.section-label {
  margin:24px 0 10px;
}

/* CUSTOM NOTICE PANELS
   Replaces Streamlit's native white alert boxes. */

.faultline-notice {
  background:linear-gradient(135deg,#172a42 0%,#101c2e 100%) !important;
  border:1px solid #405a78 !important;
  border-left:4px solid #56d8e8 !important;
  border-radius:13px !important;
  padding:15px 18px !important;
  margin:12px 0 17px 0 !important;
  box-shadow:0 7px 20px rgba(0,0,0,.18) !important;
}

.faultline-notice-title {
  font-family:'DM Mono',monospace !important;
  font-size:10px !important;
  font-weight:500 !important;
  letter-spacing:1.5px !important;
  text-transform:uppercase !important;
  color:#56d8e8 !important;
  margin-bottom:7px !important;
}

.faultline-notice-body {
  color:#edf4ff !important;
  font-family:Inter,sans-serif !important;
  font-size:12px !important;
  line-height:1.7 !important;
  opacity:1 !important;
}

.faultline-notice.warning {
  border-left-color:#f4c16b !important;
}

.faultline-notice.warning .faultline-notice-title {
  color:#f4c16b !important;
}

.faultline-notice.success {
  border-left-color:#55d6a4 !important;
}

.faultline-notice.success .faultline-notice-title {
  color:#55d6a4 !important;
}

.faultline-notice.error {
  border-left-color:#ff7188 !important;
}

.faultline-notice.error .faultline-notice-title {
  color:#ff9aaa !important;
}

/* STREAMLIT METRICS */

div[data-testid="stMetric"] {
  background:linear-gradient(145deg,#17273d,#101a2a) !important;
  border:1px solid #3a526f !important;
  border-radius:13px;
  padding:13px;
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] * {
  color:#c0d1e6 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] * {
  color:#ffffff !important;
}

/* FALLBACK ALERT STYLING */

div[data-testid="stAlert"] {
  background:linear-gradient(120deg,#172b43,#111e30) !important;
  border:1px solid #45617e !important;
  border-left:4px solid var(--cyan) !important;
  border-radius:12px !important;
  color:#ffffff !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div,
div[data-testid="stAlert"] strong {
  color:#edf4ff !important;
  opacity:1 !important;
}

/* DATA TABLES */

[data-testid="stDataFrame"],
[data-testid="stTable"] {
  background:#101a2a !important;
  border:1px solid #3a526f !important;
  border-radius:12px;
  overflow:hidden;
}

/* TABS */

button[data-baseweb="tab"] {
  color:#c3d1e3 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
  color:var(--cyan) !important;
  border-bottom-color:var(--cyan) !important;
}

/* SELECTBOXES */

div[data-baseweb="select"] > div {
  background:#142238 !important;
  border:1px solid #496482 !important;
}

div[data-baseweb="select"] * {
  color:#ffffff !important;
}

/* DROPDOWN MENU */

[data-baseweb="popover"],
[data-baseweb="menu"] {
  background:#142238 !important;
}

[data-baseweb="menu"] * {
  color:#ffffff !important;
}

/* INPUTS */

div[data-baseweb="input"] > div,
textarea,
input {
  background:#142238 !important;
  border-color:#496482 !important;
  color:#ffffff !important;
  caret-color:#56d8e8 !important;
}

input::placeholder,
textarea::placeholder {
  color:#a9bbd1 !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
  background:linear-gradient(145deg,#15263c,#101a2a) !important;
  border:1px solid #3a526f !important;
  border-radius:12px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
  color:#ffffff !important;
}

/* BUTTONS */

.stButton > button {
  background:linear-gradient(100deg,#214b7a,#394b91) !important;
  color:#ffffff !important;
  border:1px solid #587ba6 !important;
  border-radius:9px;
}

.stButton > button:hover {
  border-color:var(--cyan) !important;
  color:#ffffff !important;
  box-shadow:0 0 14px rgba(86,216,232,.22);
}

/* SIDEBAR RADIO */

[data-testid="stSidebar"] [role="radiogroup"] label {
  color:#edf4ff !important;
}

/* CHECKBOXES AND RADIO TEXT */

[data-testid="stCheckbox"] label,
[data-testid="stRadio"] label {
  color:#edf4ff !important;
}

/* SEPARATORS */

hr {
  border-color:#344961 !important;
}

/* CAPTIONS */

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * {
  color:#aebfd4 !important;
}

/* CHART CONTAINER */

[data-testid="stPlotlyChart"] {
  background:rgba(13,24,40,.30);
  border:1px solid rgba(65,91,121,.45);
  border-radius:13px;
  padding:5px;
}

/* FOOTER */

footer {
  visibility:hidden;
}
</style>
""",
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 3. ARTIFACT REGISTRY
# -----------------------------------------------------------------------------

ARTIFACTS = {
    "benchmark_results": "step54_incident_level_results.csv",
    "benchmark_summary": "step54_benchmark_summary.csv",
    "benchmark_coverage": "step54_evaluation_coverage.csv",
    "processing_failures": "step54_processing_failures.csv",
    "ground_truth_evaluation": "ground_truth_evaluation.csv",
    "ablation_results": "research_ablation_results.csv",

    "metric_events": "master_metric_anomalies.csv",
    "metric_summary": "master_metric_summary.csv",
    "metric_ranking": "step53_metric_service_ranking.csv",
    "metric_calibrated_summary": "step53_calibrated_metric_summary.csv",

    "log_templates": "master_log_templates.csv",
    "log_template_summary": "master_log_template_summary.csv",
    "log_windows": "master_log_windows.csv",
    "log_temporal_summary": "master_log_temporal_summary.csv",
    "log_events": "master_log_anomaly_events.csv",

    "trace_events": "master_trace_anomalies.csv",
    "trace_summary": "master_trace_summary.csv",
    "trace_dependencies": "master_trace_dependencies.csv",
    "trace_ranking": "step53_trace_service_ranking.csv",
    "operation_trace_audit": "step54_8_operation_trace_audit.csv",
    "operation_trace_ranking": "step54_8_operation_normalized_trace_ranking.csv",
    "parent_child_evidence": "step54_9_parent_child_evidence.csv",
    "temporal_trace_summary": "step54_9_trace_temporal_summary.csv",
    "temporal_trace_windows": "step54_9_trace_temporal_windows.csv",

    "multi_signal_ranking": "master_multi_signal_ranking.csv",
    "fusion_evidence": "three_channel_evidence_fusion.csv",
    "fusion_ranking": "three_channel_root_cause_ranking.csv",
    "graph_ranking": "graph_enhanced_root_cause_ranking.csv",
    "root_cause_ranking": "root_cause_candidate_ranking.csv",
    "root_cause_explanations": "root_cause_explanations_v2.csv",
    "service_metric_evidence": "service_metric_evidence.csv",
    "service_evidence_summary": "service_evidence_summary.csv",
    "service_trace_evidence": "service_trace_evidence.csv",
    "service_graph_features": "service_graph_features.csv",
    "dependency_edges": "dependency_graph_edges.csv",
}

# -----------------------------------------------------------------------------
# 4. DATA DIRECTORY AND LOADING
# -----------------------------------------------------------------------------

def locate_data_directory():

    candidates = [
        Path(__file__).resolve().parent / "FAULTLINE_DATA" / "processed",
        Path.cwd() / "FAULTLINE_DATA" / "processed",
        Path.cwd() / "data" / "processed",
        Path.cwd() / "processed",
        Path.cwd() / "artifacts",
        Path("/content/FAULTLINE_DATA/processed"),
    ]

    existing = [
        candidate
        for candidate in candidates
        if candidate.exists() and candidate.is_dir()
    ]

    if existing:

        return max(
            existing,
            key=lambda directory: sum(
                (directory / filename).exists()
                for filename in ARTIFACTS.values()
            ),
        )

    return candidates[0]


DATA_DIR = locate_data_directory()


@st.cache_data(show_spinner=False)
def load_csv(path_string, modified_time):

    try:

        return pd.read_csv(
            path_string,
            low_memory=False,
            encoding_errors="replace",
            on_bad_lines="skip",
        )

    except Exception:

        return None


def get_data(key):

    filename = ARTIFACTS.get(key)

    if not filename:
        return None

    path = DATA_DIR / filename

    if not path.exists():
        return None

    return load_csv(
        str(path),
        path.stat().st_mtime,
    )


def first_data(*keys):

    for key in keys:

        frame = get_data(key)

        if frame is not None and not frame.empty:
            return frame

    return None


def find_col(df, names):

    if df is None:
        return None

    lookup = {
        str(c).strip().lower(): c
        for c in df.columns
    }

    for name in names:

        if name.lower() in lookup:
            return lookup[name.lower()]

    return None


def numeric_col(df, names):

    col = find_col(df, names)

    if col is None:
        return None

    values = pd.to_numeric(
        df[col],
        errors="coerce",
    )

    return values if values.notna().any() else None


def fmt(value, digits=2):

    try:

        if pd.isna(value):
            return "—"

        number = float(value)

        if abs(number) >= 1000:
            return f"{number:,.0f}"

        return f"{number:.{digits}f}"

    except Exception:

        return (
            str(value)
            if value is not None
            else "—"
        )


# -----------------------------------------------------------------------------
# 5. REUSABLE UI HELPERS
# -----------------------------------------------------------------------------

def page_header(
    title,
    description,
    section="RELIABILITY INTELLIGENCE",
):

    st.markdown(
        f"""
        <div class="page-hero">
          <div class="eyebrow">{html.escape(str(section))}</div>
          <div class="page-title">{html.escape(str(title))}</div>
          <div class="page-desc">{html.escape(str(description))}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section(title, subtitle=None):

    st.markdown(
        f'<div class="section-label">{html.escape(str(title))}</div>',
        unsafe_allow_html=True,
    )

    if subtitle:

        st.markdown(
            f'<div class="small-muted">{html.escape(str(subtitle))}</div>',
            unsafe_allow_html=True,
        )


def metric_card(label, value, caption=""):

    st.markdown(
        f"""
        <div class="metric-card">
          <div class="metric-label">{html.escape(str(label))}</div>
          <div class="metric-value">{html.escape(str(value))}</div>
          <div class="metric-caption">{html.escape(str(caption))}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def panel(title, body):

    st.markdown(
        f'<div class="panel">'
        f'<div class="panel-title">{html.escape(str(title))}</div>'
        f'<div class="panel-copy">{html.escape(str(body))}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# FIX: Use custom HTML notice panels instead of native Streamlit alerts.
# This prevents white backgrounds and unreadable text across the app.

def notice(title, body, accent="info"):

    accent_class = {
        "info": "",
        "warning": "warning",
        "success": "success",
        "error": "error",
    }.get(accent, "")

    st.markdown(
        f"""
        <div class="faultline-notice {accent_class}">
          <div class="faultline-notice-title">
            {html.escape(str(title))}
          </div>
          <div class="faultline-notice-body">
            {html.escape(str(body))}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_df(df, height=360):

    if df is None or df.empty:

        notice(
            "NO DATA AVAILABLE",
            "No rows are available in this artifact.",
            "info",
        )
        return

    st.dataframe(
        df,
        use_container_width=True,
        height=height,
        hide_index=True,
    )


def missing(message):

    notice(
        "DATA UNAVAILABLE",
        message,
        "warning",
    )


# -----------------------------------------------------------------------------
# 6. CHART THEME
# -----------------------------------------------------------------------------

def plot_theme(fig, height=390):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(13,24,40,0.72)",

        font=dict(
            family="Inter",
            color="#edf4ff",
            size=12,
        ),

        colorway=[
            "#56d8e8",
            "#6b91ff",
            "#ae91ff",
            "#55d6a4",
            "#f4c16b",
            "#ff7188",
            "#42b8d5",
        ],

        margin=dict(
            l=25,
            r=25,
            t=65,
            b=25,
        ),

        height=height,

        legend=dict(
            bgcolor="rgba(16,26,42,0.90)",
            bordercolor="#354b68",
            borderwidth=1,
            font=dict(
                color="#edf4ff",
                size=11,
            ),
        ),

        title=dict(
            font=dict(
                color="#ffffff",
                size=17,
                family="Space Grotesk",
            ),
        ),

        xaxis=dict(
            color="#dce8f8",
            gridcolor="rgba(125,155,190,0.15)",
            zerolinecolor="#354b68",
            tickfont=dict(color="#dce8f8"),
            title_font=dict(color="#edf4ff"),
        ),

        yaxis=dict(
            color="#dce8f8",
            gridcolor="rgba(125,155,190,0.15)",
            zerolinecolor="#354b68",
            tickfont=dict(color="#dce8f8"),
            title_font=dict(color="#edf4ff"),
        ),

        hoverlabel=dict(
            bgcolor="#17283e",
            bordercolor="#56d8e8",
            font=dict(
                color="#ffffff",
                size=12,
            ),
        ),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo": False,
            "responsive": True,
        },
    )


def choose_service_column(df):

    return find_col(
        df,
        [
            "service",
            "serviceName",
            "service_name",
            "ground_truth_service",
        ],
    )


# -----------------------------------------------------------------------------
# 7. DEPENDENCY GRAPH
# -----------------------------------------------------------------------------

def make_dependency_graph(edges):

    if edges is None or edges.empty:
        return None

    source = find_col(
        edges,
        [
            "source",
            "parent",
            "parent_service",
            "source_service",
            "caller",
        ],
    )

    target = find_col(
        edges,
        [
            "target",
            "child",
            "child_service",
            "target_service",
            "callee",
        ],
    )

    weight = find_col(
        edges,
        [
            "calls",
            "call_count",
            "count",
            "weight",
            "spans",
        ],
    )

    if source is None or target is None:
        return None

    graph = edges[
        [source, target] + ([weight] if weight else [])
    ].copy()

    graph.columns = (
        ["source", "target"]
        + (["weight"] if weight else [])
    )

    graph["source"] = graph["source"].astype(str)
    graph["target"] = graph["target"].astype(str)

    graph = graph[
        (graph["source"] != "nan")
        & (graph["target"] != "nan")
    ]

    graph = graph[
        graph["source"] != graph["target"]
    ]

    if graph.empty:
        return None

    if "weight" not in graph:
        graph["weight"] = 1

    graph["weight"] = pd.to_numeric(
        graph["weight"],
        errors="coerce",
    ).fillna(1)

    nodes = sorted(
        set(graph["source"]).union(graph["target"])
    )

    n = len(nodes)

    positions = {
        node: (
            math.cos(2 * math.pi * i / max(n, 1)),
            math.sin(2 * math.pi * i / max(n, 1)),
        )
        for i, node in enumerate(nodes)
    }

    edge_x, edge_y = [], []
    annotations = []

    for row in graph.itertuples(index=False):

        src, dst = row[0], row[1]

        x0, y0 = positions[src]
        x1, y1 = positions[dst]

        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

        annotations.append(
            dict(
                x=x1,
                y=y1,
                ax=x0,
                ay=y0,
                xref="x",
                yref="y",
                axref="x",
                ayref="y",
                showarrow=True,
                arrowhead=3,
                arrowsize=1.1,
                arrowwidth=1.1,
                arrowcolor="#7a9abb",
            )
        )

    node_x = [
        positions[node][0]
        for node in nodes
    ]

    node_y = [
        positions[node][1]
        for node in nodes
    ]

    degree = {
        node: 0
        for node in nodes
    }

    for row in graph.itertuples(index=False):

        degree[row[0]] += 1
        degree[row[1]] += 1

    node_trace = go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers+text",
        text=nodes,
        textposition="bottom center",

        textfont=dict(
            color="#ffffff",
            size=11,
        ),

        marker=dict(
            size=[
                18 + min(degree[node] * 2, 20)
                for node in nodes
            ],

            color=[
                degree[node]
                for node in nodes
            ],

            colorscale=[
                [0, "#45617f"],
                [0.5, "#477fc0"],
                [1, "#56d8e8"],
            ],

            showscale=True,

            colorbar=dict(
                title="Degree",
                tickfont=dict(color="#ffffff"),
                title_font=dict(color="#ffffff"),
            ),

            line=dict(
                width=1.5,
                color="#d8f7ff",
            ),
        ),

        hovertemplate="%{text}<extra>Service</extra>",
    )

    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        mode="lines",

        line=dict(
            width=1.6,
            color="#6485aa",
        ),

        hoverinfo="skip",
    )

    fig = go.Figure([
        edge_trace,
        node_trace,
    ])

    fig.update_layout(
        annotations=annotations,
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        showlegend=False,
        height=560,
        title="Observed service-to-service trace dependencies",
    )

    return fig, graph


# -----------------------------------------------------------------------------
# 8. SIDEBAR / DATA STATUS
# -----------------------------------------------------------------------------

available = []
missing_artifacts = []

for key, filename in ARTIFACTS.items():

    path = DATA_DIR / filename

    if path.exists():

        available.append(
            (
                key,
                filename,
                path.stat().st_size,
            )
        )

    else:

        missing_artifacts.append(
            (key, filename)
        )


with st.sidebar:

    st.markdown(
        """
        <div style="padding:12px 0 18px">
          <div class="eyebrow">FRONTIER//26</div>
          <div style="
              font:700 27px 'Space Grotesk';
              margin-top:5px;
              color:#ffffff
          ">
            FAULTLINE<span style="color:#56d8e8">.AI</span>
          </div>
          <div style="
              font-size:10px;
              letter-spacing:1px;
              color:#b6c9e0
          ">
            RELIABILITY INTELLIGENCE
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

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
        label_visibility="visible",
    )

    st.markdown("---")

    st.markdown(
        f'<span class="status-chip">'
        f'{len(available)} ARTIFACTS FOUND'
        f'</span>',
        unsafe_allow_html=True,
    )

    st.caption(f"Data source: {DATA_DIR}")

    if st.button(
        "Refresh data cache",
        use_container_width=True,
    ):

        st.cache_data.clear()
        st.rerun()

    st.caption(
        "Research build • Evidence-first • Human approval required"
    )


# -----------------------------------------------------------------------------
# 9. COMMAND CENTER
# -----------------------------------------------------------------------------

if page == "Command Center":

    st.markdown(
        """
        <div class="hero">
          <div class="hero-kicker">
            AUTONOMOUS SOFTWARE RELIABILITY ENGINEERING
          </div>

          <div class="hero-title">
            Understand failures.<br>
            Trace the evidence.
          </div>

          <div class="hero-desc">
            A research-oriented incident investigation workspace
            combining metric, log and trace analysis with
            service-dependency evidence and multi-incident
            benchmark evaluation.
          </div>

          <div style="margin-top:17px">
            <span class="status-chip">
              RESEARCH PIPELINE • ARTIFACT MODE
            </span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    benchmark = get_data("benchmark_results")
    metric_events = get_data("metric_events")
    trace_events = get_data("trace_events")
    log_templates = get_data("log_templates")

    fusion = first_data(
        "multi_signal_ranking",
        "fusion_ranking",
        "operation_trace_ranking",
    )

    section(
        "SYSTEM SNAPSHOT",
        "Counts are derived from available CSV artifacts.",
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        count = (
            benchmark["case"].nunique()
            if benchmark is not None
            and "case" in benchmark
            else 0
        )

        metric_card(
            "BENCHMARK INCIDENTS",
            fmt(count, 0) if count else "—",
            "Unique cases in benchmark results",
        )

    with c2:

        metric_card(
            "METRIC EVENTS",
            fmt(len(metric_events), 0)
            if metric_events is not None
            else "—",
            "Rows in master metric event file",
        )

    with c3:

        metric_card(
            "TRACE EVENTS",
            fmt(len(trace_events), 0)
            if trace_events is not None
            else "—",
            "Rows in master trace event file",
        )

    with c4:

        metric_card(
            "LOG TEMPLATES",
            fmt(len(log_templates), 0)
            if log_templates is not None
            else "—",
            "Rows in normalized template inventory",
        )

    section(
        "BENCHMARK PERFORMANCE",
        "The full multi-channel configuration is reported as an exploratory benchmark result.",
    )

    summary = get_data("benchmark_summary")

    if summary is not None and not summary.empty:

        show_df(summary, 220)

        cfg = find_col(
            summary,
            ["configuration", "config"],
        )

        top1 = find_col(
            summary,
            [
                "top1_accuracy",
                "top1_rate",
                "top1",
            ],
        )

        top3 = find_col(
            summary,
            [
                "top3_accuracy",
                "top3_rate",
                "top3",
            ],
        )

        if cfg and (top1 or top3):

            chart = summary.copy()

            melt_cols = [
                col
                for col in [top1, top3]
                if col is not None
            ]

            for col in melt_cols:

                chart[col] = pd.to_numeric(
                    chart[col],
                    errors="coerce",
                )

            chart_long = chart.melt(
                id_vars=[cfg],
                value_vars=melt_cols,
                var_name="metric",
                value_name="score",
            )

            chart_long = chart_long.dropna(
                subset=["score"]
            )

            # Normalize percentage values only when stored as 0-100.
            # Values already stored between 0 and 1 remain unchanged.
            if (
                not chart_long.empty
                and chart_long["score"].max() > 1
                and chart_long["score"].max() <= 100
            ):

                chart_long["score"] = (
                    chart_long["score"] / 100
                )

            fig = px.bar(
                chart_long,
                x=cfg,
                y="score",
                color="metric",
                barmode="group",
                title="Top-1 and Top-3 accuracy by configuration",
                text_auto=".2f",
            )

            fig.update_yaxes(
                tickformat=".0%"
            )

            plot_theme(fig, 350)

    else:

        missing(
            "Benchmark summary file is not available."
        )

    section(
        "CURRENT EVIDENCE RANKING",
        "Exploratory score ordering only; scores are not calibrated probabilities.",
    )

    if fusion is not None:

        service = choose_service_column(fusion)

        score = find_col(
            fusion,
            [
                "fusion_score",
                "combined_score",
                "score",
                "rank_score",
                "operation_normalized_score",
            ],
        )

        if service and score:

            view = fusion.copy()

            view[score] = pd.to_numeric(
                view[score],
                errors="coerce",
            )

            view = (
                view
                .dropna(subset=[score])
                .sort_values(score, ascending=False)
                .head(12)
            )

            fig = px.bar(
                view,
                x=score,
                y=service,
                orientation="h",
                title="Highest available service evidence scores",
                color=score,
                color_continuous_scale=[
                    "#263e68",
                    "#477fc0",
                    "#56d8e8",
                ],
            )

            fig.update_layout(
                yaxis=dict(autorange="reversed")
            )

            plot_theme(fig, 390)

        else:

            show_df(fusion.head(15))

    else:

        missing("No ranking artifact was found.")

    a, b = st.columns(2)

    with a:

        panel(
            "Evidence-first analysis",
            "Deterministic telemetry processing is treated as the evidence layer. Statistical anomalies and service relationships are investigative signals, not proof of causation.",
        )

    with b:

        panel(
            "Safe remediation philosophy",
            "This research dashboard does not execute production changes. Proposed remediation requires isolated validation and explicit human approval.",
        )


# -----------------------------------------------------------------------------
# 10. INCIDENT INVESTIGATION
# -----------------------------------------------------------------------------

elif page == "Incident Investigation":

    page_header(
        "Incident Investigation",
        "Inspect benchmark incidents, compare ranking configurations and review the limits of the available evidence.",
        "CASE-LEVEL FORENSICS",
    )

    results = get_data("benchmark_results")

    if results is None or results.empty:

        missing(
            "Benchmark incident-level results are unavailable."
        )

    else:

        case_col = find_col(
            results,
            ["case", "case_id"],
        )

        config_col = find_col(
            results,
            ["configuration", "config"],
        )

        gt_col = find_col(
            results,
            [
                "ground_truth_service",
                "ground_truth",
            ],
        )

        rank_col = find_col(
            results,
            [
                "ground_truth_rank",
                "gt_rank",
            ],
        )

        if not case_col:

            show_df(results)

        else:

            cases = sorted(
                results[case_col]
                .dropna()
                .astype(str)
                .unique()
            )

            if not cases:

                notice(
                    "NO VALID INCIDENTS",
                    "No valid incident IDs were found in benchmark results.",
                    "warning",
                )
                st.stop()

            selected_case = st.selectbox(
                "Select benchmark incident",
                cases,
            )

            incident = results[
                results[case_col].astype(str)
                == selected_case
            ].copy()

            if config_col:

                incident = incident.sort_values(
                    config_col
                )

            st.markdown(
                f"### `{selected_case}`"
            )

            if gt_col and not incident.empty:

                st.markdown(
                    f"**Ground-truth service:** `{incident[gt_col].iloc[0]}`"
                )

            if rank_col:

                rank_values = pd.to_numeric(
                    incident[rank_col],
                    errors="coerce",
                )

                best = (
                    rank_values.min()
                    if rank_values.notna().any()
                    else np.nan
                )

                worst = (
                    rank_values.max()
                    if rank_values.notna().any()
                    else np.nan
                )

                c1, c2, c3 = st.columns(3)

                with c1:

                    metric_card(
                        "BEST GT RANK",
                        fmt(best, 0),
                        "Across available configurations",
                    )

                with c2:

                    metric_card(
                        "WORST GT RANK",
                        fmt(worst, 0),
                        "Across available configurations",
                    )

                with c3:

                    evaluated_col = find_col(
                        incident,
                        ["evaluated"],
                    )

                    evaluated = (
                        int(
                            incident[evaluated_col]
                            .fillna(False)
                            .astype(bool)
                            .sum()
                        )
                        if evaluated_col
                        else len(incident)
                    )

                    metric_card(
                        "CONFIGURATION ROWS",
                        fmt(len(incident), 0),
                        f"{evaluated} evaluated rows",
                    )

            if config_col and rank_col:

                plot = incident.copy()

                plot[rank_col] = pd.to_numeric(
                    plot[rank_col],
                    errors="coerce",
                )

                fig = px.bar(
                    plot,
                    x=config_col,
                    y=rank_col,
                    color=config_col,
                    title="Ground-truth service rank by configuration",
                )

                fig.update_yaxes(
                    autorange="reversed",
                    dtick=1,
                )

                plot_theme(fig, 330)

            section("INCIDENT RESULT TABLE")

            show_df(incident, 300)

            section("AVAILABLE TELEMETRY EVIDENCE")

            tabs = st.tabs([
                "Metric evidence",
                "Log evidence",
                "Trace evidence",
                "Dependency evidence",
            ])

            with tabs[0]:

                data = get_data("metric_events")

                if data is not None:

                    st.caption(
                        "This is the available metric event artifact. It is not automatically filtered by incident ID because its schema may not contain a matching incident identifier."
                    )

                    show_df(data.head(150))

                else:

                    missing(
                        "Metric event artifact unavailable."
                    )

            with tabs[1]:

                data = get_data("log_templates")

                if data is not None:
                    show_df(data.head(150))
                else:
                    missing(
                        "Log template artifact unavailable."
                    )

            with tabs[2]:

                data = get_data("trace_events")

                if data is not None:
                    show_df(data.head(150))
                else:
                    missing(
                        "Trace event artifact unavailable."
                    )

            with tabs[3]:

                data = first_data(
                    "trace_dependencies",
                    "dependency_edges",
                )

                if data is not None:
                    show_df(data)
                else:
                    missing(
                        "Dependency edge artifact unavailable."
                    )

            notice(
                "EVIDENCE LIMITATION",
                "The incident-level benchmark file contains ranking outcomes. It does not contain the full per-incident metric/log/trace evidence for all 90 benchmark cases. Do not interpret a rank as causal proof.",
                "warning",
            )


# -----------------------------------------------------------------------------
# 11. TELEMETRY INTELLIGENCE
# -----------------------------------------------------------------------------

elif page == "Telemetry Intelligence":

    page_header(
        "Telemetry Intelligence",
        "Explore the three observability channels, their anomaly summaries and service-level coverage.",
        "MULTI-SIGNAL OBSERVABILITY",
    )

    tabs = st.tabs([
        "Metrics",
        "Logs",
        "Multi-signal fusion",
        "Coverage",
    ])

    with tabs[0]:

        section("METRIC ANOMALY ANALYSIS")

        summary = first_data(
            "metric_summary",
            "metric_ranking",
            "metric_calibrated_summary",
        )

        events = get_data("metric_events")

        if summary is not None:

            show_df(summary, 350)

            service = choose_service_column(summary)

            count_col = find_col(
                summary,
                [
                    "total_anomalies",
                    "anomalies",
                    "anomaly_count",
                    "metric_anomalies",
                ],
            )

            if service and count_col:

                fig = px.bar(
                    summary,
                    x=service,
                    y=count_col,
                    title="Metric anomaly events by service",
                    color=count_col,
                    color_continuous_scale=[
                        "#263e68",
                        "#477fc0",
                        "#56d8e8",
                    ],
                )

                plot_theme(fig, 350)

        elif events is not None:

            show_df(events.head(500))

        else:

            missing(
                "No metric summary or event artifact is available."
            )

        if events is not None:

            with st.expander(
                "Inspect metric anomaly event rows"
            ):

                show_df(events.head(500), 420)

    with tabs[1]:

        section(
            "LOG TEMPLATE AND TEMPORAL ANALYSIS"
        )

        summary = first_data(
            "log_temporal_summary",
            "log_template_summary",
        )

        windows = get_data("log_windows")
        templates = get_data("log_templates")

        if summary is not None:
            show_df(summary, 300)

        if windows is not None:

            st.markdown(
                "#### Temporal log windows"
            )

            show_df(windows.tail(300), 360)

        if templates is not None:

            with st.expander(
                "Normalized log template inventory"
            ):

                show_df(templates.head(500), 420)

        if all(
            x is None
            for x in [summary, windows, templates]
        ):

            missing(
                "No log analysis artifacts are available."
            )

    with tabs[2]:

        section(
            "MULTI-SIGNAL SERVICE RANKING"
        )

        fusion = first_data(
            "multi_signal_ranking",
            "fusion_ranking",
            "fusion_evidence",
        )

        if fusion is None:

            missing(
                "Multi-signal ranking artifact is unavailable."
            )

        else:

            show_df(fusion, 350)

            service = choose_service_column(fusion)

            score_cols = [
                c
                for c in fusion.columns
                if any(
                    k in c.lower()
                    for k in [
                        "metric",
                        "log",
                        "trace",
                        "fusion",
                        "score",
                    ]
                )
                and pd.api.types.is_numeric_dtype(
                    fusion[c]
                )
            ]

            if service and score_cols:

                selected_score = st.selectbox(
                    "Score column",
                    score_cols,
                )

                chart = fusion.copy()

                chart[selected_score] = pd.to_numeric(
                    chart[selected_score],
                    errors="coerce",
                )

                chart = (
                    chart
                    .dropna(subset=[selected_score])
                    .sort_values(
                        selected_score,
                        ascending=False,
                    )
                )

                fig = px.bar(
                    chart,
                    x=service,
                    y=selected_score,
                    title=f"{selected_score} by service",
                    color=selected_score,
                    color_continuous_scale=[
                        "#263e68",
                        "#477fc0",
                        "#56d8e8",
                    ],
                )

                plot_theme(fig, 350)

            st.caption(
                "The current multi-signal score is exploratory. It is not a calibrated probability."
            )

    with tabs[3]:

        section(
            "SERVICE-LEVEL CHANNEL COVERAGE"
        )

        metric = get_data("metric_summary")
        log = get_data("log_template_summary")
        trace = get_data("trace_summary")

        service_sets = {}

        for name, frame in [
            ("Metrics", metric),
            ("Logs", log),
            ("Traces", trace),
        ]:

            col = choose_service_column(frame)

            service_sets[name] = (
                set(
                    frame[col]
                    .dropna()
                    .astype(str)
                )
                if frame is not None and col
                else set()
            )

        all_services = sorted(
            set().union(*service_sets.values())
        )

        if not all_services:

            missing(
                "Service-level summary artifacts are unavailable."
            )

        else:

            rows = []

            for service in all_services:

                rows.append(
                    {
                        "service": service,

                        "metrics": (
                            "Present"
                            if service in service_sets["Metrics"]
                            else "Missing"
                        ),

                        "logs": (
                            "Present"
                            if service in service_sets["Logs"]
                            else "Missing"
                        ),

                        "traces": (
                            "Present"
                            if service in service_sets["Traces"]
                            else "Missing"
                        ),

                        "channel_count": sum(
                            service in s
                            for s in service_sets.values()
                        ),
                    }
                )

            coverage = pd.DataFrame(rows)

            show_df(coverage, 420)

            st.caption(
                "Service labels are matched literally. Similar names such as frontend and frontendservice are not automatically merged."
            )


# -----------------------------------------------------------------------------
# 12. ROOT CAUSE ANALYSIS
# -----------------------------------------------------------------------------

elif page == "Root Cause Analysis":

    page_header(
        "Root Cause Analysis",
        "Compare candidate rankings, inspect graph evidence and read evidence-grounded explanations without overstating causality.",
        "EVIDENCE FUSION & DIAGNOSIS",
    )

    tabs = st.tabs([
        "Candidate ranking",
        "Evidence fusion",
        "Dependency network",
        "Explanations",
    ])

    with tabs[0]:

        ranking = first_data(
            "graph_ranking",
            "fusion_ranking",
            "root_cause_ranking",
            "multi_signal_ranking",
        )

        if ranking is None:

            missing(
                "No root-cause ranking artifact is available."
            )

        else:

            show_df(ranking, 380)

            service = choose_service_column(ranking)

            score = find_col(
                ranking,
                [
                    "fusion_score",
                    "combined_score",
                    "score",
                    "rank_score",
                    "operation_normalized_score",
                ],
            )

            if service and score:

                chart = ranking.copy()

                chart[score] = pd.to_numeric(
                    chart[score],
                    errors="coerce",
                )

                chart = (
                    chart
                    .dropna(subset=[score])
                    .sort_values(
                        score,
                        ascending=False,
                    )
                    .head(15)
                )

                fig = px.bar(
                    chart,
                    x=score,
                    y=service,
                    orientation="h",
                    title="Candidate service ranking",
                    color=score,
                    color_continuous_scale=[
                        "#263e68",
                        "#477fc0",
                        "#56d8e8",
                    ],
                )

                fig.update_layout(
                    yaxis=dict(autorange="reversed")
                )

                plot_theme(fig, 400)

            notice(
                "RANKING IS NOT CAUSATION",
                "A ranking is a prioritization of evidence, not a causal conclusion. Confirm with incident context and controlled experiments.",
                "warning",
            )

    with tabs[1]:

        fusion = get_data("fusion_evidence")

        if fusion is not None:
            show_df(fusion, 420)
        else:
            missing(
                "Three-channel fusion evidence is unavailable."
            )

        ablation = get_data("ablation_results")

        if ablation is not None:

            section("ABLATION OUTPUT")
            show_df(ablation, 300)

    with tabs[2]:

        edges = first_data(
            "trace_dependencies",
            "dependency_edges",
        )

        if edges is None:

            missing(
                "No dependency edge artifact is available."
            )

        else:

            built = make_dependency_graph(edges)

            if built is None:

                notice(
                    "DEPENDENCY SCHEMA NOT RECOGNIZED",
                    "The dependency file was found, but recognizable source and target columns were not detected.",
                    "warning",
                )

                show_df(edges)

            else:

                fig, normalized_edges = built

                plot_theme(fig, 570)

                st.markdown(
                    "#### Observed dependency edges"
                )

                show_df(
                    normalized_edges.sort_values(
                        "weight",
                        ascending=False,
                    ),
                    300,
                )

                st.caption(
                    "Edges represent observed parent-child service relationships in the trace data; they do not establish fault propagation or causation."
                )

    with tabs[3]:

        explanations = get_data(
            "root_cause_explanations"
        )

        if explanations is None or explanations.empty:

            missing(
                "Root-cause explanation artifact is unavailable or contains no rows."
            )

        else:

            show_df(explanations, 420)

            text_cols = [
                c
                for c in explanations.columns
                if explanations[c].dtype == "object"
            ]

            if text_cols:

                chosen = st.selectbox(
                    "Text field to inspect",
                    text_cols,
                )

                idx = st.number_input(
                    "Row number",
                    min_value=0,
                    max_value=len(explanations) - 1,
                    value=0,
                    step=1,
                )

                st.markdown(
                    "#### Selected explanation"
                )

                st.write(
                    str(
                        explanations.iloc[int(idx)][chosen]
                    )
                )


# -----------------------------------------------------------------------------
# 13. TRACE FORENSICS
# -----------------------------------------------------------------------------

elif page == "Trace Forensics":

    page_header(
        "Trace Forensics",
        "Inspect operation-normalized trace behavior, parent-child evidence and temporal trace summaries.",
        "DISTRIBUTED TRACE ANALYSIS",
    )

    tabs = st.tabs([
        "Trace summary",
        "Operation analysis",
        "Parent-child evidence",
        "Temporal analysis",
    ])

    with tabs[0]:

        summary = get_data("trace_summary")
        events = get_data("trace_events")

        if summary is not None:

            show_df(summary, 360)

            service = choose_service_column(summary)

            duration = find_col(
                summary,
                [
                    "median_duration",
                    "mean_duration",
                    "p95_duration",
                    "mean",
                ],
            )

            if service and duration:

                fig = px.bar(
                    summary,
                    x=service,
                    y=duration,
                    title=f"{duration} by service",
                    color=duration,
                    color_continuous_scale=[
                        "#263e68",
                        "#477fc0",
                        "#56d8e8",
                    ],
                )

                plot_theme(fig, 350)

        else:

            missing(
                "Trace summary artifact unavailable."
            )

        if events is not None:

            with st.expander(
                "Inspect trace anomaly rows"
            ):

                show_df(events.head(500), 420)

    with tabs[1]:

        audit = get_data("operation_trace_audit")
        ranking = get_data("operation_trace_ranking")

        if ranking is not None:

            section(
                "OPERATION-NORMALIZED SERVICE RANKING"
            )

            show_df(ranking, 350)

        if audit is not None:

            section(
                "OPERATION-LEVEL TRACE AUDIT"
            )

            show_df(audit, 420)

        if audit is None and ranking is None:

            missing(
                "Operation-normalized trace artifacts unavailable."
            )

        notice(
            "TRACE INTERPRETATION LIMITATION",
            "The 99th-percentile operation threshold makes anomaly rates similar by construction. Do not interpret the resulting rank as a validated RCA score.",
            "warning",
        )

    with tabs[2]:

        parent_child = get_data(
            "parent_child_evidence"
        )

        dependencies = get_data(
            "trace_dependencies"
        )

        if parent_child is not None:

            show_df(parent_child, 400)

        elif dependencies is not None:

            show_df(dependencies, 350)

        else:

            missing(
                "Parent-child trace evidence is unavailable."
            )

    with tabs[3]:

        temporal_summary = get_data(
            "temporal_trace_summary"
        )

        temporal_windows = get_data(
            "temporal_trace_windows"
        )

        if temporal_summary is not None:
            show_df(temporal_summary, 320)

        if temporal_windows is not None:

            section(
                "TRACE TEMPORAL WINDOWS"
            )

            show_df(temporal_windows, 420)

        if (
            temporal_summary is None
            and temporal_windows is None
        ):

            missing(
                "Temporal trace artifacts unavailable."
            )


# -----------------------------------------------------------------------------
# 14. BENCHMARK & RESEARCH
# -----------------------------------------------------------------------------

elif page == "Benchmark & Research":

    page_header(
        "Benchmark & Research",
        "Review multi-incident evaluation, configuration comparisons, fault-type patterns and experimental limitations.",
        "RESEARCH EVALUATION",
    )

    summary = get_data("benchmark_summary")
    results = get_data("benchmark_results")
    coverage = get_data("benchmark_coverage")
    ablation = get_data("ablation_results")

    if summary is not None and not summary.empty:

        section("BENCHMARK SUMMARY")

        show_df(summary, 260)

        cfg = find_col(
            summary,
            ["configuration", "config"],
        )

        metric_cols = [
            c
            for c in [
                "top1_accuracy",
                "top1_rate",
                "top1",
                "top3_accuracy",
                "top3_rate",
                "top3",
                "mean_reciprocal_rank",
            ]
            if c in summary.columns
        ]

        if cfg and metric_cols:

            long = summary.melt(
                id_vars=[cfg],
                value_vars=metric_cols,
                var_name="metric",
                value_name="score",
            )

            long["score"] = pd.to_numeric(
                long["score"],
                errors="coerce",
            )

            long = long.dropna(
                subset=["score"]
            )

            percentage_metrics = [
                "top1_accuracy",
                "top1_rate",
                "top1",
                "top3_accuracy",
                "top3_rate",
                "top3",
            ]

            mask = long["metric"].isin(
                percentage_metrics
            )

            if (
                mask.any()
                and long.loc[mask, "score"].max() > 1
                and long.loc[mask, "score"].max() <= 100
            ):

                long.loc[mask, "score"] = (
                    long.loc[mask, "score"] / 100
                )

            fig = px.bar(
                long,
                x=cfg,
                y="score",
                color="metric",
                barmode="group",
                title="Benchmark metrics by configuration",
                text_auto=".2f",
            )

            fig.update_yaxes(
                tickformat=".0%"
            )

            plot_theme(fig, 380)

    else:

        missing(
            "Benchmark summary artifact unavailable."
        )

    if results is not None and not results.empty:

        section(
            "FILTERED INCIDENT-LEVEL RESULTS"
        )

        config_col = find_col(
            results,
            ["configuration", "config"],
        )

        service_col = find_col(
            results,
            [
                "ground_truth_service",
                "ground_truth",
            ],
        )

        filtered = results.copy()

        filters = st.columns(2)

        with filters[0]:

            if config_col:

                selected_configs = st.multiselect(
                    "Configurations",
                    sorted(
                        filtered[config_col]
                        .dropna()
                        .astype(str)
                        .unique()
                    ),
                    default=sorted(
                        filtered[config_col]
                        .dropna()
                        .astype(str)
                        .unique()
                    ),
                )

                filtered = filtered[
                    filtered[config_col]
                    .astype(str)
                    .isin(selected_configs)
                ]

        with filters[1]:

            if service_col:

                selected_services = st.multiselect(
                    "Ground-truth services",
                    sorted(
                        filtered[service_col]
                        .dropna()
                        .astype(str)
                        .unique()
                    ),
                )

                if selected_services:

                    filtered = filtered[
                        filtered[service_col]
                        .astype(str)
                        .isin(selected_services)
                    ]

        show_df(filtered, 420)

        if service_col and config_col:

            rank_col = find_col(
                filtered,
                [
                    "ground_truth_rank",
                    "gt_rank",
                ],
            )

            if rank_col:

                chart = filtered.copy()

                chart[rank_col] = pd.to_numeric(
                    chart[rank_col],
                    errors="coerce",
                )

                grouped = (
                    chart
                    .groupby(
                        [
                            service_col,
                            config_col,
                        ],
                        dropna=False,
                    )[rank_col]
                    .mean()
                    .reset_index()
                )

                fig = px.bar(
                    grouped,
                    x=service_col,
                    y=rank_col,
                    color=config_col,
                    barmode="group",
                    title="Mean ground-truth rank by service and configuration",
                )

                fig.update_yaxes(
                    autorange="reversed"
                )

                plot_theme(fig, 400)

    if coverage is not None:

        section("EVALUATION COVERAGE")

        show_df(coverage, 220)

    if ablation is not None:

        section("ABLATION RESULTS")

        show_df(ablation, 300)

    notice(
        "RESEARCH LIMITATION",
        "The 90 RE2-OB incidents cover repeated scenarios across a small number of ground-truth services and fault types. Treat the current metrics as exploratory benchmark results, not an independent generalization estimate. Use incident/fault-grouped validation and a held-out test set before claiming generalization.",
        "warning",
    )


# -----------------------------------------------------------------------------
# 15. SYSTEM ARCHITECTURE
# -----------------------------------------------------------------------------

elif page == "System Architecture":

    page_header(
        "System Architecture",
        "A transparent view of the implemented research pipeline and the intended future autonomous workflow.",
        "PLATFORM DESIGN & IMPLEMENTATION STATUS",
    )

    section("CURRENT RESEARCH PIPELINE")

    stages = [
        (
            "01",
            "Telemetry inputs",
            "Metrics, application logs and distributed traces from benchmark cases.",
        ),
        (
            "02",
            "Normalization & quality",
            "Schema checks, timestamp handling, service identity and channel coverage.",
        ),
        (
            "03",
            "Anomaly detection",
            "Robust metric and trace analysis plus normalized log-template and temporal analysis.",
        ),
        (
            "04",
            "Evidence fusion",
            "Service-level signal combination and exploratory candidate rankings.",
        ),
        (
            "05",
            "Benchmark evaluation",
            "Incident-level Top-1, Top-3, MRR and configuration comparisons.",
        ),
        (
            "06",
            "Research dashboard",
            "Interactive inspection of artifacts, limitations and evidence summaries.",
        ),
    ]

    for number, title, body in stages:

        st.markdown(
            f'<div class="panel">'
            f'<span class="eyebrow">{number}</span>'
            f'<div class="panel-title">{html.escape(title)}</div>'
            f'<div class="panel-copy">{html.escape(body)}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    section("IMPLEMENTATION STATUS")

    status = pd.DataFrame(
        [
            [
                "Metric anomaly analysis",
                "Implemented research pipeline",
                "CSV artifacts",
            ],
            [
                "Log template / temporal analysis",
                "Implemented research pipeline",
                "CSV artifacts",
            ],
            [
                "Trace duration / dependency analysis",
                "Implemented research pipeline",
                "CSV artifacts",
            ],
            [
                "Multi-channel ranking",
                "Experimental",
                "Exploratory score fusion",
            ],
            [
                "Multi-incident benchmark",
                "Implemented baseline",
                "90 RE2-OB incidents",
            ],
            [
                "LangGraph LLM agents",
                "Planned / not represented as live agents here",
                "Do not claim autonomous LLM investigation",
            ],
            [
                "RAG with grounded citations",
                "Prototype / planned",
                "Not a live production retrieval service",
            ],
            [
                "Sandbox remediation",
                "Planned",
                "No production execution",
            ],
            [
                "Human approval and audit service",
                "Planned",
                "Dashboard is read-only",
            ],
        ],
        columns=[
            "Component",
            "Status",
            "Evidence / note",
        ],
    )

    show_df(status, 360)

    section("SAFETY AND SCIENTIFIC BOUNDARIES")

    panel(
        "No automatic production changes",
        "This dashboard is a read-only research interface. It does not execute remediation against production systems.",
    )

    panel(
        "Correlation is not causation",
        "Service dependencies and anomaly co-occurrence support investigation, but do not prove the root cause.",
    )

    panel(
        "Scores are not probabilities",
        "Exploratory ranks and clipped anomaly scores should not be presented as calibrated confidence.",
    )


# -----------------------------------------------------------------------------
# 16. ARTIFACT REGISTRY
# -----------------------------------------------------------------------------

elif page == "Artifact Registry":

    page_header(
        "Artifact Registry",
        "Inspect the processed research files available to this deployment, their sizes and missing optional artifacts.",
        "DATA INTEGRITY & PROVENANCE",
    )

    c1, c2, c3 = st.columns(3)

    with c1:

        metric_card(
            "EXPECTED ARTIFACTS",
            fmt(len(ARTIFACTS), 0),
            "Registered by dashboard",
        )

    with c2:

        metric_card(
            "AVAILABLE",
            fmt(len(available), 0),
            "Files found in processed directory",
        )

    with c3:

        metric_card(
            "MISSING",
            fmt(len(missing_artifacts), 0),
            "Optional or not uploaded",
        )

    section("AVAILABLE FILES")

    if available:

        available_df = pd.DataFrame(
            available,
            columns=[
                "artifact_key",
                "filename",
                "bytes",
            ],
        )

        available_df["size_mb"] = (
            available_df["bytes"]
            / (1024 * 1024)
        ).round(3)

        show_df(
            available_df[
                [
                    "artifact_key",
                    "filename",
                    "size_mb",
                ]
            ],
            480,
        )

    else:

        missing(
            "No registered artifacts were found. Check the FAULTLINE_DATA/processed folder."
        )

    section("MISSING / OPTIONAL FILES")

    if missing_artifacts:

        missing_df = pd.DataFrame(
            missing_artifacts,
            columns=[
                "artifact_key",
                "expected_filename",
            ],
        )

        show_df(missing_df, 360)

        st.caption(
            "Missing files do not stop the app. Pages display a clear message when an optional artifact is unavailable."
        )

    else:

        notice(
            "DATA INTEGRITY VERIFIED",
            "All registered artifacts are present.",
            "success",
        )

    section("DATA DIRECTORY")

    st.code(str(DATA_DIR))

    st.caption(
        "This dashboard reads processed CSV files only. Large raw trace exports are intentionally not required for the deployed interface."
    )


# -----------------------------------------------------------------------------
# 17. GLOBAL FOOTNOTE
# -----------------------------------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="
        display:flex;
        justify-content:space-between;
        gap:12px;
        flex-wrap:wrap
    ">
      <span class="small-muted">
        FAULTLINE AI • FRONTIER//26 • Research dashboard
      </span>

      <span class="small-muted">
        Evidence-first analysis • Read-only deployment • Human oversight
      </span>
    </div>
    """,
    unsafe_allow_html=True,
)
