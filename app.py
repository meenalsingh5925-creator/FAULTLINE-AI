
# ============================================================================
# FAULTLINE AI
# Autonomous Software Reliability Engineering & Root Cause Investigation
# Research Dashboard | FRONTIER//26
# ============================================================================

import math
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go


# ============================================================================
# 1. PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="FAULTLINE AI | Reliability Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================================
# 2. GLOBAL DESIGN SYSTEM
# ============================================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #080b12;
    --surface: #101725;
    --surface2: #141e30;
    --surface3: #19263a;
    --border: #293b55;
    --text: #e8edf7;
    --muted: #94a3b8;
    --cyan: #56d8e8;
    --blue: #638bff;
    --purple: #a78bfa;
    --red: #ff647c;
    --green: #4adea2;
    --amber: #f5bd61;
}

/* Main application */

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(53,99,190,.13), transparent 36%),
        radial-gradient(ellipse at 90% 8%, rgba(133,87,200,.11), transparent 32%),
        linear-gradient(135deg, #080b12, #0a1020 55%, #080b12);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(8,11,18,.92);
}

[data-testid="stAppViewContainer"] {
    background: transparent;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#0b1422,#080e18);
    border-right: 1px solid #293b55;
}

[data-testid="stSidebar"] * {
    color: #e8edf7;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding-top: 5px;
    padding-bottom: 5px;
}

[data-testid="stSidebar"] hr {
    border-color: #293b55;
}

/* Typography */

h1, h2, h3, h4 {
    color: #edf4ff !important;
    font-family: 'Space Grotesk', sans-serif !important;
}

p, li, label, span {
    color: inherit;
}

[data-testid="stCaptionContainer"] {
    color: #94a3b8 !important;
}

/* Page hero */

.page-hero {
    background:
        radial-gradient(circle at 90% 10%, rgba(86,216,232,.12), transparent 32%),
        linear-gradient(125deg,#152943,#111a2b 55%,#191a36);
    border: 1px solid #365170;
    border-radius: 20px;
    padding: 27px 30px;
    margin: 5px 0 25px 0;
    box-shadow: 0 14px 40px rgba(0,0,0,.22);
}

.hero-kicker {
    color: #56d8e8;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.hero-title {
    color: #f5f8ff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(30px,4vw,48px);
    line-height: 1.12;
    font-weight: 700;
    letter-spacing: -1.5px;
}

.hero-description {
    color: #b4c2d7;
    max-width: 850px;
    font-size: 13px;
    line-height: 1.8;
    margin-top: 12px;
}

/* Individual page headers */

.page-header {
    background:
        linear-gradient(110deg,rgba(32,63,101,.75),rgba(20,29,49,.94));
    border: 1px solid #314967;
    border-left: 4px solid #56d8e8;
    border-radius: 13px;
    padding: 18px 22px;
    margin: 5px 0 20px 0;
}

.page-header h1 {
    font-size: 27px;
    margin: 0;
}

.page-header p {
    color: #aab8ce;
    font-size: 12px;
    margin: 7px 0 0 0;
}

/* Section headings */

.section-label {
    color: #56d8e8;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin: 25px 0 10px 0;
}

.section-subtitle {
    color: #94a3b8;
    font-size: 12px;
    margin-bottom: 13px;
}

/* Cards */

.metric-card {
    background: linear-gradient(145deg,#152238,#101725);
    border: 1px solid #30445f;
    border-radius: 14px;
    padding: 17px 18px;
    min-height: 112px;
    box-shadow: 0 8px 22px rgba(0,0,0,.14);
}

.metric-label {
    color: #9aabc2;
    font-family: 'DM Mono',monospace;
    font-size: 9px;
    letter-spacing: 1.4px;
    text-transform: uppercase;
}

.metric-value {
    color: #f1f6ff;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 28px;
    font-weight: 700;
    margin-top: 9px;
}

.metric-caption {
    color: #91a1b7;
    font-size: 10px;
    margin-top: 4px;
}

.panel {
    background: linear-gradient(145deg,#121e30,#0f1725);
    border: 1px solid #293b55;
    border-radius: 14px;
    padding: 18px;
    margin-bottom: 14px;
}

.panel-title {
    color: #edf4ff;
    font-family: 'Space Grotesk',sans-serif;
    font-weight: 600;
    font-size: 16px;
    margin-bottom: 7px;
}

.panel-description {
    color: #a1b0c5;
    font-size: 12px;
    line-height: 1.7;
}

.status-chip {
    display: inline-block;
    padding: 5px 10px;
    border: 1px solid #27685b;
    background: rgba(74,222,162,.09);
    border-radius: 30px;
    color: #4adea2 !important;
    font-family: 'DM Mono',monospace;
    font-size: 9px;
    letter-spacing: 1px;
}

/* Streamlit metric */

div[data-testid="stMetric"] {
    background: #111c2d;
    border: 1px solid #293b55;
    border-radius: 13px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #a5b4c8 !important;
}

div[data-testid="stMetricValue"] {
    color: #f1f6ff !important;
}

/* Notifications: FIXED DARK BACKGROUNDS */

div[data-testid="stAlert"] {
    background: #17263a !important;
    border: 1px solid #365473 !important;
    border-left: 4px solid #56d8e8 !important;
    border-radius: 11px !important;
    color: #edf4ff !important;
}

div[data-testid="stAlert"] * {
    color: #edf4ff !important;
}

div[data-testid="stAlert"] svg {
    fill: #56d8e8 !important;
}

div[data-testid="stNotification"] {
    background: #17263a !important;
    color: #edf4ff !important;
}

/* Success, warning, error and info variations */

div[data-testid="stAlert"][kind="success"] {
    background: #102b27 !important;
    border-color: #286d5a !important;
}

div[data-testid="stAlert"][kind="warning"] {
    background: #302719 !important;
    border-color: #86652d !important;
}

div[data-testid="stAlert"][kind="error"] {
    background: #321b27 !important;
    border-color: #91435a !important;
}

/* Dataframes and tables */

[data-testid="stDataFrame"] {
    background: #101725 !important;
    border: 1px solid #30435e !important;
    border-radius: 12px !important;
    overflow: hidden;
}

[data-testid="stDataFrame"] * {
    color: #e8edf7 !important;
}

[data-testid="stTable"] {
    background: #101725 !important;
    border: 1px solid #30435e !important;
    border-radius: 12px !important;
}

[data-testid="stTable"] table {
    background: #101725 !important;
    color: #e8edf7 !important;
}

[data-testid="stTable"] th {
    background: #1b2a40 !important;
    color: #56d8e8 !important;
}

[data-testid="stTable"] td {
    background: #111c2c !important;
    color: #e8edf7 !important;
}

/* Inputs */

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    background: #111c2d !important;
    border-color: #344a68 !important;
    color: #edf4ff !important;
}

div[data-baseweb="select"] *,
div[data-baseweb="input"] *,
div[data-baseweb="textarea"] * {
    color: #edf4ff !important;
}

[data-baseweb="popover"] {
    background: #142137 !important;
}

[data-baseweb="menu"] {
    background: #142137 !important;
}

[data-baseweb="menu"] * {
    color: #edf4ff !important;
}

/* Tabs */

button[data-baseweb="tab"] {
    color: #a9bad0 !important;
    background: transparent !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #56d8e8 !important;
    border-bottom-color: #56d8e8 !important;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(100deg,#24517f,#394c92) !important;
    border: 1px solid #42618c !important;
    color: #ffffff !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
}

.stButton > button:hover {
    border-color: #56d8e8 !important;
    color: #ffffff !important;
    box-shadow: 0 0 15px rgba(86,216,232,.12);
}

/* Expanders */

[data-testid="stExpander"] {
    background: #111c2d !important;
    border: 1px solid #293b55 !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] summary {
    color: #edf4ff !important;
}

/* Dividers */

hr {
    border-color: #293b55 !important;
}

/* Footer */

footer {
    visibility: hidden;
}

.small-muted {
    color: #94a3b8 !important;
    font-size: 11px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================================
# 3. DATA DIRECTORY
# ============================================================================

def locate_data_directory():

    candidates = [
        Path("/content/FAULTLINE_DATA/processed"),
        Path("FAULTLINE_DATA/processed"),
        Path("data/processed"),
        Path("processed"),
        Path("artifacts")
    ]

    for path in candidates:
        if path.exists() and path.is_dir():
            return path

    return Path("FAULTLINE_DATA/processed")


DATA_DIR = locate_data_directory()


# ============================================================================
# 4. ARTIFACT REGISTRY
# ============================================================================

ARTIFACTS = {

    "benchmark_results": "step54_incident_level_results.csv",
    "benchmark_summary": "step54_benchmark_summary.csv",
    "benchmark_coverage": "step54_evaluation_coverage.csv",
    "processing_failures": "step54_processing_failures.csv",

    "metric_anomalies": "master_metric_anomalies.csv",
    "metric_summary": "master_metric_summary.csv",

    "log_templates": "master_log_templates.csv",
    "log_summary": "master_log_template_summary.csv",
    "log_windows": "master_log_windows.csv",
    "log_temporal_summary": "master_log_temporal_summary.csv",
    "log_anomaly_events": "master_log_anomaly_events.csv",

    "trace_anomalies": "master_trace_anomalies.csv",
    "trace_summary": "master_trace_summary.csv",
    "trace_dependencies": "master_trace_dependencies.csv",

    "multi_signal_ranking": "master_multi_signal_ranking.csv",

    "fusion_ranking": "three_channel_root_cause_ranking.csv",
    "fusion_evidence": "three_channel_evidence_fusion.csv",
    "graph_ranking": "graph_enhanced_root_cause_ranking.csv",
    "candidate_ranking": "root_cause_candidate_ranking.csv",
    "root_cause_explanations": "root_cause_explanations_v2.csv",

    "service_metric_evidence": "service_metric_evidence.csv",
    "service_evidence_summary": "service_evidence_summary.csv",
    "service_trace_evidence": "service_trace_evidence.csv",
    "service_graph_features": "service_graph_features.csv",
    "dependency_edges": "dependency_graph_edges.csv",

    "operation_trace_audit": "step54_8_operation_trace_audit.csv",
    "operation_trace_ranking": "step54_8_operation_normalized_trace_ranking.csv",

    "parent_child_evidence": "step54_9_parent_child_evidence.csv",
    "temporal_trace_summary": "step54_9_trace_temporal_summary.csv",
    "temporal_trace_windows": "step54_9_trace_temporal_windows.csv",

    "metric_ranking": "step53_metric_service_ranking.csv",
    "trace_ranking": "step53_trace_service_ranking.csv",
    "calibrated_metric_summary": "step53_calibrated_metric_summary.csv",
    "detector_comparison": "step53_detector_comparison.csv"
}


# ============================================================================
# 5. DATA LOADING AND VALIDATION
# ============================================================================

@st.cache_data(show_spinner=False)
def load_artifact(filename):

    path = DATA_DIR / filename

    if not path.exists():
        return None

    try:
        return pd.read_csv(path, low_memory=False)

    except Exception:
        return None


def get_data(key):

    filename = ARTIFACTS.get(key)

    if filename is None:
        return None

    return load_artifact(filename)


def first_existing(*keys):

    for key in keys:

        data = get_data(key)

        if data is not None and not data.empty:
            return data

    return None


def available_artifacts():

    rows = []

    for key, filename in ARTIFACTS.items():

        path = DATA_DIR / filename

        if path.exists():

            rows.append({
                "artifact": key,
                "filename": filename,
                "size_kb": round(path.stat().st_size / 1024, 2),
                "status": "AVAILABLE"
            })

    return pd.DataFrame(rows)


def missing_artifacts():

    rows = []

    for key, filename in ARTIFACTS.items():

        if not (DATA_DIR / filename).exists():

            rows.append({
                "artifact": key,
                "expected_filename": filename,
                "status": "NOT FOUND"
            })

    return pd.DataFrame(rows)


def find_column(df, possibilities):

    if df is None:
        return None

    lookup = {
        str(col).strip().lower(): col
        for col in df.columns
    }

    for name in possibilities:

        if name.strip().lower() in lookup:
            return lookup[name.strip().lower()]

    return None


def numeric_series(df, column):

    if df is None or column not in df.columns:
        return pd.Series(dtype=float)

    return pd.to_numeric(df[column], errors="coerce")


def safe_number(value, default=0):

    try:

        if pd.isna(value):
            return default

        return float(value)

    except Exception:
        return default


def format_number(value):

    try:
        return f"{float(value):,.0f}"

    except Exception:
        return "—"


def clean_display(df):

    if df is None:
        return pd.DataFrame()

    result = df.copy()

    result = result.replace(
        [np.inf, -np.inf],
        np.nan
    )

    return result


# ============================================================================
# 6. SHARED UI COMPONENTS
# ============================================================================

def page_header(title, subtitle):

    st.markdown(f"""
    <div class="page-header">
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def section_header(title, subtitle=None):

    st.markdown(
        f'<div class="section-label">{title}</div>',
        unsafe_allow_html=True
    )

    if subtitle:

        st.markdown(
            f'<div class="section-subtitle">{subtitle}</div>',
            unsafe_allow_html=True
        )


def metric_card(label, value, caption=""):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def show_missing(message):

    st.info(
        message + " The corresponding artifact may not be present "
        "in the processed data directory."
    )


def show_dataframe(df, height=350):

    if df is None or df.empty:

        st.info("No data is currently available for this section.")
        return

    display = clean_display(df)

    st.dataframe(
        display,
        use_container_width=True,
        height=height,
        hide_index=True
    )


def dark_plot(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#d6e2f2",
            size=11
        ),
        margin=dict(
            l=25,
            r=25,
            t=55,
            b=25
        ),
        height=height,
        legend=dict(
            bgcolor="rgba(12,20,34,.7)",
            bordercolor="#293b55",
            borderwidth=1
        ),
        hoverlabel=dict(
            bgcolor="#17263a",
            bordercolor="#56d8e8",
            font=dict(color="#ffffff")
        )
    )

    fig.update_xaxes(
        gridcolor="rgba(130,150,180,.12)",
        zerolinecolor="rgba(130,150,180,.2)"
    )

    fig.update_yaxes(
        gridcolor="rgba(130,150,180,.12)",
        zerolinecolor="rgba(130,150,180,.2)"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def show_empty_state(title, description):

    st.markdown(f"""
    <div class="panel">
        <div class="panel-title">{title}</div>
        <div class="panel-description">{description}</div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================================
# 7. ADVANCED SERVICE DEPENDENCY GRAPH
# ============================================================================

def build_dependency_graph(df):

    if df is None or df.empty:
        return None

    source_col = find_column(
        df,
        [
            "parent_service",
            "source",
            "source_service",
            "caller",
            "parent"
        ]
    )

    target_col = find_column(
        df,
        [
            "child_service",
            "target",
            "target_service",
            "callee",
            "serviceName",
            "child"
        ]
    )

    weight_col = find_column(
        df,
        [
            "observed_calls",
            "call_count",
            "calls",
            "count",
            "weight",
            "observations"
        ]
    )

    if source_col is None or target_col is None:
        return None

    edges = df[
        [source_col, target_col]
    ].copy()

    edges.columns = ["source", "target"]

    if weight_col:

        edges["weight"] = pd.to_numeric(
            df[weight_col],
            errors="coerce"
        ).fillna(1)

    else:
        edges["weight"] = 1

    edges = edges.dropna(
        subset=["source", "target"]
    )

    edges["source"] = edges["source"].astype(str)
    edges["target"] = edges["target"].astype(str)

    edges = edges[
        (edges["source"] != "") &
        (edges["target"] != "") &
        (edges["source"] != "nan") &
        (edges["target"] != "nan")
    ]

    edges = edges.groupby(
        ["source", "target"],
        as_index=False
    )["weight"].sum()

    if edges.empty:
        return None

    nodes = sorted(
        set(edges["source"]) |
        set(edges["target"])
    )

    if len(nodes) < 2:
        return None

    # Deterministic circular layout.
    # It avoids random node movement between Streamlit reruns.

    positions = {}

    radius = max(1.0, len(nodes) / 4)

    for i, node in enumerate(nodes):

        angle = (
            2 * math.pi * i / len(nodes)
        ) - math.pi / 2

        positions[node] = (
            radius * math.cos(angle),
            radius * math.sin(angle)
        )

    # Node connection counts.

    incoming = {
        node: 0
        for node in nodes
    }

    outgoing = {
        node: 0
        for node in nodes
    }

    for _, edge in edges.iterrows():

        outgoing[edge["source"]] += 1
        incoming[edge["target"]] += 1

    # Edge layer.

    edge_x = []
    edge_y = []

    for _, edge in edges.iterrows():

        x0, y0 = positions[edge["source"]]
        x1, y1 = positions[edge["target"]]

        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=edge_x,
            y=edge_y,
            mode="lines",
            line=dict(
                width=1.5,
                color="rgba(86,216,232,.42)"
            ),
            hoverinfo="skip",
            name="Service connections"
        )
    )

    # Arrow indicators on edges.

    for _, edge in edges.iterrows():

        x0, y0 = positions[edge["source"]]
        x1, y1 = positions[edge["target"]]

        fig.add_annotation(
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
            arrowsize=1,
            arrowwidth=1,
            arrowcolor="rgba(86,216,232,.55)",
            opacity=.75
        )

    node_x = [
        positions[node][0]
        for node in nodes
    ]

    node_y = [
        positions[node][1]
        for node in nodes
    ]

    node_sizes = [
        24 + 5 * (incoming[node] + outgoing[node])
        for node in nodes
    ]

    node_hover = [
        (
            f"<b>{node}</b><br>"
            f"Incoming connections: {incoming[node]}<br>"
            f"Outgoing connections: {outgoing[node]}"
        )
        for node in nodes
    ]

    node_colors = [
        incoming[node] + outgoing[node]
        for node in nodes
    ]

    fig.add_trace(
        go.Scatter(
            x=node_x,
            y=node_y,
            mode="markers+text",
            text=nodes,
            textposition="bottom center",
            textfont=dict(
                size=10,
                color="#e8edf7"
            ),
            hovertext=node_hover,
            hoverinfo="text",
            marker=dict(
                size=node_sizes,
                color=node_colors,
                colorscale=[
                    [0, "#38577e"],
                    [.5, "#638bff"],
                    [1, "#56d8e8"]
                ],
                showscale=True,
                colorbar=dict(
                    title="Connections",
                    thickness=10,
                    tickfont=dict(color="#b7c7da")
                ),
                line=dict(
                    color="#d7f8ff",
                    width=1.1
                )
            ),
            name="Services"
        )
    )

    fig.update_layout(
        title="Interactive Service Dependency Network",
        showlegend=False,
        height=620,
        xaxis=dict(
            visible=False,
            showgrid=False,
            zeroline=False
        ),
        yaxis=dict(
            visible=False,
            showgrid=False,
            zeroline=False,
            scaleanchor="x",
            scaleratio=1
        )
    )

    return fig


# ============================================================================
# 8. SIDEBAR NAVIGATION
# ============================================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:12px 0 20px 0;">
        <div style="
            font-family:'DM Mono';
            color:#56d8e8;
            font-size:10px;
            letter-spacing:3px;">
            FRONTIER//26
        </div>

        <div style="
            font-family:'Space Grotesk';
            color:#f1f5ff;
            font-size:27px;
            font-weight:700;
            margin-top:6px;">
            FAULTLINE<span style="color:#56d8e8">.AI</span>
        </div>

        <div style="
            color:#94a3b8;
            font-size:9px;
            letter-spacing:1.5px;
            margin-top:4px;">
            RELIABILITY INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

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
            "Artifact Registry"
        ],
        label_visibility="visible"
    )

    st.markdown("---")

    st.markdown(
        '<div class="small-muted">RESEARCH BUILD</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<span class="status-chip">LOCAL ARTIFACT MODE</span>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Data directory: {DATA_DIR}"
    )


# ============================================================================
# 9. COMMAND CENTER
# ============================================================================

if page == "Command Center":

    st.markdown("""
    <div class="page-hero">
        <div class="hero-kicker">
            AUTONOMOUS SOFTWARE RELIABILITY ENGINEERING
        </div>

        <div class="hero-title">
            Understand failures.<br>
            Trace the evidence.
        </div>

        <div class="hero-description">
            FAULTLINE AI is a research-oriented reliability investigation
            platform combining telemetry analysis, anomaly detection,
            distributed trace evidence, service relationships and
            benchmark-driven root cause evaluation.
        </div>

        <div style="margin-top:18px;">
            <span class="status-chip">EVIDENCE-FIRST RESEARCH SYSTEM</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    benchmark = get_data("benchmark_results")
    metrics = get_data("metric_anomalies")
    traces = get_data("trace_anomalies")
    logs = get_data("log_templates")

    section_header(
        "SYSTEM SNAPSHOT",
        "Counts reflect the available research artifacts."
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        case_col = find_column(
            benchmark,
            ["case", "case_id"]
        )

        if benchmark is not None and case_col:

            cases = benchmark[case_col].nunique()

            metric_card(
                "BENCHMARK INCIDENTS",
                format_number(cases),
                "Unique evaluated cases"
            )

        else:

            metric_card(
                "BENCHMARK INCIDENTS",
                "—",
                "Artifact unavailable"
            )

    with c2:

        metric_card(
            "METRIC ANOMALIES",
            format_number(len(metrics))
            if metrics is not None else "—",
            "Available metric events"
        )

    with c3:

        metric_card(
            "TRACE ANOMALIES",
            format_number(len(traces))
            if traces is not None else "—",
            "Available trace events"
        )

    with c4:

        metric_card(
            "LOG TEMPLATES",
            format_number(len(logs))
            if logs is not None else "—",
            "Extracted templates"
        )

    section_header("CURRENT EVIDENCE RANKING")

    ranking = first_existing(
        "multi_signal_ranking",
        "fusion_ranking",
        "operation_trace_ranking"
    )

    if ranking is not None:

        service_col = find_column(
            ranking,
            ["service", "serviceName", "service_name"]
        )

        score_col = find_column(
            ranking,
            [
                "fusion_score",
                "combined_score",
                "operation_normalized_score",
                "score",
                "rank_score",
                "final_score"
            ]
        )

        if service_col and score_col:

            chart = ranking.copy()

            chart[score_col] = pd.to_numeric(
                chart[score_col],
                errors="coerce"
            )

            chart = chart.dropna(
                subset=[score_col]
            )

            chart = chart.sort_values(
                score_col,
                ascending=False
            ).head(12)

            fig = px.bar(
                chart,
                x=score_col,
                y=service_col,
                orientation="h",
                title="Highest-ranked available service evidence",
                color=score_col,
                color_continuous_scale=[
                    "#273c63",
                    "#638bff",
                    "#56d8e8"
                ]
            )

            fig.update_layout(
                yaxis=dict(autorange="reversed")
            )

            dark_plot(fig)

        else:

            show_dataframe(
                ranking.head(12)
            )

        st.caption(
            "Scores are evidence-ranking outputs. They are not "
            "necessarily calibrated probabilities or proof of causality."
        )

    else:

        show_missing(
            "No ranking artifact was found."
        )

    section_header("RESEARCH PRINCIPLES")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">
                Evidence-driven investigation
            </div>
            <div class="panel-description">
                Deterministic telemetry processing provides measurable
                evidence. Statistical anomaly scores and service
                relationships are investigative signals, not proof
                of causation.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">
                Controlled remediation
            </div>
            <div class="panel-description">
                Proposed changes should be validated in isolation.
                Production modifications require explicit human
                approval and are not performed by this dashboard.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ============================================================================
# 10. INCIDENT INVESTIGATION
# ============================================================================

elif page == "Incident Investigation":

    page_header(
        "Incident Investigation",
        "Explore benchmark incidents and compare available root-cause evidence."
    )

    results = get_data("benchmark_results")

    if results is None or results.empty:

        show_missing(
            "Benchmark incident results are unavailable."
        )

    else:

        case_col = find_column(
            results,
            ["case", "case_id"]
        )

        gt_col = find_column(
            results,
            ["ground_truth_service", "ground_truth"]
        )

        config_col = find_column(
            results,
            ["configuration", "config"]
        )

        rank_col = find_column(
            results,
            ["ground_truth_rank", "gt_rank"]
        )

        if case_col is None:

            show_dataframe(results)

        else:

            cases = sorted(
                results[case_col]
                .dropna()
                .astype(str)
                .unique()
            )

            selected_case = st.selectbox(
                "Select benchmark incident",
                cases
            )

            incident = results[
                results[case_col].astype(str)
                == selected_case
            ].copy()

            st.markdown(
                f"### Incident: `{selected_case}`"
            )

            if gt_col and not incident.empty:

                st.info(
                    "Ground-truth service: "
                    + str(incident[gt_col].iloc[0])
                )

            if config_col and rank_col:

                st.markdown("#### Configuration comparison")

                cols = st.columns(
                    min(3, len(incident))
                )

                for i, (_, row) in enumerate(
                    incident.iterrows()
                ):

                    if i >= len(cols):
                        break

                    with cols[i]:

                        rank = safe_number(
                            row[rank_col],
                            default=np.nan
                        )

                        rank_text = (
                            f"Rank {rank:.0f}"
                            if not np.isnan(rank)
                            else "Unavailable"
                        )

                        metric_card(
                            str(row[config_col]).upper(),
                            rank_text,
                            "Ground-truth service rank"
                        )

            display_columns = [
                col for col in [
                    case_col,
                    gt_col,
                    config_col,
                    "metric_services",
                    "log_services",
                    "trace_services",
                    "candidate_services",
                    "evaluated",
                    "top1",
                    "top3",
                    "reciprocal_rank",
                    rank_col
                ]
                if col and col in incident.columns
            ]

            show_dataframe(
                incident[display_columns]
                if display_columns
                else incident
            )

            st.markdown("#### Incident interpretation")

            if rank_col:

                ranks = numeric_series(
                    incident,
                    rank_col
                ).dropna()

                if not ranks.empty:

                    best = ranks.min()

                    st.write(
                        f"The best ground-truth rank among the "
                        f"available configurations is **{best:.0f}**."
                    )

                    st.caption(
                        "A rank of 1 means the ground-truth service "
                        "was ranked first. It does not establish "
                        "that the service caused the incident."
                    )


# ============================================================================
# 11. TELEMETRY INTELLIGENCE
# ============================================================================

elif page == "Telemetry Intelligence":

    page_header(
        "Telemetry Intelligence",
        "Investigate metrics, logs and cross-channel evidence."
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Metrics",
        "Logs",
        "Multi-Signal Ranking",
        "Coverage"
    ])

    # METRICS

    with tab1:

        section_header(
            "METRIC ANOMALY EVIDENCE"
        )

        summary = first_existing(
            "metric_summary",
            "metric_ranking"
        )

        events = get_data(
            "metric_anomalies"
        )

        if summary is not None:

            show_dataframe(summary)

            service_col = find_column(
                summary,
                ["service", "serviceName"]
            )

            score_col = find_column(
                summary,
                [
                    "total_anomalies",
                    "anomalies",
                    "anomaly_count",
                    "max_anomaly_rate",
                    "mean_anomaly_rate"
                ]
            )

            if service_col and score_col:

                chart = summary.copy()

                chart[score_col] = pd.to_numeric(
                    chart[score_col],
                    errors="coerce"
                )

                chart = chart.dropna(
                    subset=[score_col]
                )

                fig = px.bar(
                    chart,
                    x="service" if "service" in chart.columns
                    else service_col,
                    y=score_col,
                    title="Metric anomaly evidence by service",
                    color=score_col,
                    color_continuous_scale=[
                        "#34466c",
                        "#638bff",
                        "#56d8e8"
                    ]
                )

                dark_plot(fig)

        elif events is not None:

            show_dataframe(
                events.head(500)
            )

        else:

            show_missing(
                "Metric artifacts are unavailable."
            )

    # LOGS

    with tab2:

        section_header(
            "LOG INTELLIGENCE"
        )

        log_summary = get_data(
            "log_temporal_summary"
        )

        log_windows = get_data(
            "log_windows"
        )

        log_templates = get_data(
            "log_templates"
        )

        log_events = get_data(
            "log_anomaly_events"
        )

        if log_summary is not None:

            st.markdown("#### Temporal log summary")
            show_dataframe(log_summary)

        if log_windows is not None:

            st.markdown("#### Temporal log windows")
            show_dataframe(
                log_windows.tail(300)
            )

        if log_templates is not None:

            st.markdown("#### Log template inventory")
            show_dataframe(
                log_templates.head(300)
            )

        if log_events is not None:

            st.markdown("#### Log anomaly events")
            show_dataframe(
                log_events.head(300)
            )

        if all(
            x is None
            for x in [
                log_summary,
                log_windows,
                log_templates,
                log_events
            ]
        ):

            show_missing(
                "Log artifacts are unavailable."
            )

    # MULTI-SIGNAL

    with tab3:

        section_header(
            "MULTI-SIGNAL EVIDENCE FUSION"
        )

        fusion = first_existing(
            "multi_signal_ranking",
            "fusion_evidence",
            "fusion_ranking"
        )

        if fusion is not None:

            show_dataframe(fusion)

            service_col = find_column(
                fusion,
                ["service", "serviceName", "service_name"]
            )

            score_cols = [
                col for col in fusion.columns
                if any(
                    word in col.lower()
                    for word in [
                        "metric",
                        "log",
                        "trace",
                        "fusion",
                        "score"
                    ]
                )
                and pd.api.types.is_numeric_dtype(
                    fusion[col]
                )
            ]

            if service_col and score_cols:

                selected_score = st.selectbox(
                    "Select evidence score",
                    score_cols,
                    key="telemetry_fusion_score"
                )

                chart = fusion.copy()

                chart[selected_score] = pd.to_numeric(
                    chart[selected_score],
                    errors="coerce"
                )

                chart = chart.dropna(
                    subset=[selected_score]
                )

                chart = chart.sort_values(
                    selected_score,
                    ascending=False
                )

                fig = px.bar(
                    chart,
                    x=selected_score,
                    y=service_col,
                    orientation="h",
                    title=f"Service ranking: {selected_score}",
                    color=selected_score,
                    color_continuous_scale=[
                        "#34466c",
                        "#638bff",
                        "#56d8e8"
                    ]
                )

                fig.update_layout(
                    yaxis=dict(autorange="reversed")
                )

                dark_plot(fig)

        else:

            show_missing(
                "Multi-signal evidence artifacts are unavailable."
            )

    # COVERAGE

    with tab4:

        section_header(
            "TELEMETRY SERVICE COVERAGE",
            "Number of distinct services represented in each artifact."
        )

        coverage_sources = [
            ("Metrics", get_data("metric_summary")),
            ("Logs", get_data("log_temporal_summary")),
            ("Traces", get_data("trace_summary"))
        ]

        rows = []

        for name, df in coverage_sources:

            if df is None:
                continue

            service_col = find_column(
                df,
                ["service", "serviceName", "service_name"]
            )

            count = (
                df[service_col].nunique()
                if service_col
                else len(df)
            )

            rows.append({
                "channel": name,
                "service_count": int(count)
            })

        if rows:

            coverage_df = pd.DataFrame(rows)

            show_dataframe(coverage_df)

            fig = px.bar(
                coverage_df,
                x="channel",
                y="service_count",
                title="Services represented by telemetry channel",
                color="channel",
                color_discrete_sequence=[
                    "#56d8e8",
                    "#638bff",
                    "#a78bfa"
                ]
            )

            dark_plot(fig)

        else:

            show_missing(
                "Telemetry coverage artifacts are unavailable."
            )


# ============================================================================
# 12. ROOT CAUSE ANALYSIS
# ============================================================================

elif page == "Root Cause Analysis":

    page_header(
        "Root Cause Analysis",
        "Explore candidate rankings, service dependencies and temporal propagation."
    )

    tab1, tab2, tab3 = st.tabs([
        "Candidate Ranking",
        "Dependency Network",
        "Propagation"
    ])

    # CANDIDATE RANKING

    with tab1:

        ranking = first_existing(
            "fusion_ranking",
            "graph_ranking",
            "candidate_ranking",
            "multi_signal_ranking"
        )

        if ranking is not None:

            show_dataframe(ranking)

            service_col = find_column(
                ranking,
                ["service", "serviceName", "service_name"]
            )

            score_col = find_column(
                ranking,
                [
                    "score",
                    "fusion_score",
                    "combined_score",
                    "rank_score",
                    "final_score"
                ]
            )

            if service_col and score_col:

                chart = ranking.copy()

                chart[score_col] = pd.to_numeric(
                    chart[score_col],
                    errors="coerce"
                )

                chart = chart.dropna(
                    subset=[score_col]
                )

                chart = chart.sort_values(
                    score_col,
                    ascending=False
                )

                fig = px.bar(
                    chart,
                    x=score_col,
                    y=service_col,
                    orientation="h",
                    title="Root-cause candidate evidence ranking",
                    color=score_col,
                    color_continuous_scale=[
                        "#34466c",
                        "#638bff",
                        "#56d8e8"
                    ]
                )

                fig.update_layout(
                    yaxis=dict(autorange="reversed")
                )

                dark_plot(fig)

            st.warning(
                "Candidate rankings are evidence-based hypotheses. "
                "They do not establish causal root cause."
            )

        else:

            show_missing(
                "Root-cause ranking artifacts are unavailable."
            )

    # DEPENDENCY NETWORK

    with tab2:

        section_header(
            "SERVICE DEPENDENCY NETWORK",
            "Explore observed parent-child service relationships."
        )

        dependencies = first_existing(
            "trace_dependencies",
            "dependency_edges"
        )

        if dependencies is not None:

            graph = build_dependency_graph(
                dependencies
            )

            if graph is not None:

                layout_col, info_col = st.columns(
                    [3, 1]
                )

                with info_col:

                    source_col = find_column(
                        dependencies,
                        [
                            "parent_service",
                            "source",
                            "source_service",
                            "parent"
                        ]
                    )

                    target_col = find_column(
                        dependencies,
                        [
                            "child_service",
                            "target",
                            "target_service",
                            "serviceName",
                            "child"
                        ]
                    )

                    nodes = set()

                    if source_col and target_col:

                        nodes.update(
                            dependencies[source_col]
                            .dropna().astype(str).tolist()
                        )

                        nodes.update(
                            dependencies[target_col]
                            .dropna().astype(str).tolist()
                        )

                    metric_card(
                        "SERVICES",
                        str(len(nodes)),
                        "Distinct graph nodes"
                    )

                    metric_card(
                        "RELATIONSHIPS",
                        str(len(dependencies)),
                        "Artifact rows"
                    )

                    st.caption(
                        "Edges represent observed relationships, "
                        "not proven causal dependencies."
                    )

                with layout_col:

                    dark_plot(
                        graph,
                        height=620
                    )

                st.markdown("#### Raw dependency evidence")
                show_dataframe(dependencies)

            else:

                st.warning(
                    "The dependency artifact exists, but the expected "
                    "source and target columns could not be identified."
                )

                show_dataframe(dependencies)

        else:

            show_missing(
                "No dependency graph artifact was found."
            )

    # PROPAGATION

    with tab3:

        propagation = get_data(
            "parent_child_evidence"
        )

        if propagation is not None:

            show_dataframe(propagation)

            parent_col = find_column(
                propagation,
                ["parent_service"]
            )

            child_col = find_column(
                propagation,
                ["child_service", "serviceName"]
            )

            parent_rate = find_column(
                propagation,
                ["parent_anomaly_rate"]
            )

            child_rate = find_column(
                propagation,
                ["child_anomaly_rate"]
            )

            joint_rate = find_column(
                propagation,
                ["both_anomalous_rate"]
            )

            if (
                parent_col and
                child_col and
                parent_rate and
                child_rate
            ):

                plot_data = propagation.copy()

                plot_data[parent_rate] = pd.to_numeric(
                    plot_data[parent_rate],
                    errors="coerce"
                )

                plot_data[child_rate] = pd.to_numeric(
                    plot_data[child_rate],
                    errors="coerce"
                )

                kwargs = {}

                if joint_rate:
                    kwargs["color"] = joint_rate

                fig = px.scatter(
                    plot_data,
                    x=parent_rate,
                    y=child_rate,
                    hover_name=parent_col,
                    hover_data=[child_col],
                    title="Parent-child anomaly relationship",
                    **kwargs
                )

                dark_plot(fig)

            st.warning(
                "Parent-child co-occurrence indicates association, "
                "not proof that one service caused another service's anomaly."
            )

        else:

            show_missing(
                "Parent-child propagation evidence is unavailable."
            )


# ============================================================================
# 13. TRACE FORENSICS
# ============================================================================

elif page == "Trace Forensics":

    page_header(
        "Trace Forensics",
        "Operation-level latency, temporal patterns and distributed trace evidence."
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Trace Overview",
        "Operation Analysis",
        "Temporal Analysis",
        "Parent-Child Evidence"
    ])

    # OVERVIEW

    with tab1:

        summary = get_data(
            "trace_summary"
        )

        anomalies = get_data(
            "trace_anomalies"
        )

        if summary is not None:

            show_dataframe(summary)

            service_col = find_column(
                summary,
                ["serviceName", "service"]
            )

            anomaly_col = find_column(
                summary,
                [
                    "duration_anomalies",
                    "anomalies",
                    "trace_anomaly_rate",
                    "anomaly_count"
                ]
            )

            if service_col and anomaly_col:

                chart = summary.copy()

                chart[anomaly_col] = pd.to_numeric(
                    chart[anomaly_col],
                    errors="coerce"
                )

                chart = chart.dropna(
                    subset=[anomaly_col]
                )

                fig = px.bar(
                    chart,
                    x=service_col,
                    y=anomaly_col,
                    title="Trace anomaly evidence by service",
                    color=anomaly_col,
                    color_continuous_scale=[
                        "#34466c",
                        "#638bff",
                        "#56d8e8"
                    ]
                )

                dark_plot(fig)

        if anomalies is not None:

            st.markdown("#### Trace anomaly records")

            show_dataframe(
                anomalies.head(500)
            )

        if summary is None and anomalies is None:

            show_missing(
                "Trace artifacts are unavailable."
            )

    # OPERATION ANALYSIS

    with tab2:

        operation_ranking = get_data(
            "operation_trace_ranking"
        )

        operation_audit = get_data(
            "operation_trace_audit"
        )

        if operation_ranking is not None:

            st.markdown(
                "#### Operation-normalized service ranking"
            )

            show_dataframe(
                operation_ranking
            )

        if operation_audit is not None:

            st.markdown(
                "#### Operation-level trace audit"
            )

            severity_col = find_column(
                operation_audit,
                ["tail_severity"]
            )

            if severity_col:

                audit = operation_audit.copy()

                audit[severity_col] = pd.to_numeric(
                    audit[severity_col],
                    errors="coerce"
                )

                audit = audit.sort_values(
                    severity_col,
                    ascending=False
                )

                show_dataframe(
                    audit.head(500)
                )

            else:

                show_dataframe(
                    operation_audit.head(500)
                )

        if (
            operation_ranking is None and
            operation_audit is None
        ):

            show_missing(
                "Step 54.8 operation-level artifacts are unavailable."
            )

        st.caption(
            "A 99th-percentile threshold produces approximately "
            "1% exceedances by construction. This is not independently "
            "validated root-cause confidence."
        )

    # TEMPORAL ANALYSIS

    with tab3:

        temporal_summary = get_data(
            "temporal_trace_summary"
        )

        temporal_windows = get_data(
            "temporal_trace_windows"
        )

        if temporal_summary is not None:

            st.markdown(
                "#### Service temporal summary"
            )

            show_dataframe(
                temporal_summary
            )

        if temporal_windows is not None:

            st.markdown(
                "#### Temporal trace windows"
            )

            service_col = find_column(
                temporal_windows,
                ["serviceName", "service"]
            )

            if service_col:

                services = sorted(
                    temporal_windows[service_col]
                    .dropna()
                    .astype(str)
                    .unique()
                )

                selected_service = st.selectbox(
                    "Filter by service",
                    ["All services"] + services,
                    key="trace_temporal_service"
                )

                if selected_service != "All services":

                    temporal_windows = temporal_windows[
                        temporal_windows[service_col].astype(str)
                        == selected_service
                    ]

            show_dataframe(
                temporal_windows.tail(500)
            )

        if (
            temporal_summary is None and
            temporal_windows is None
        ):

            show_missing(
                "Step 54.9 temporal trace artifacts are unavailable."
            )

    # PARENT CHILD

    with tab4:

        parent_child = get_data(
            "parent_child_evidence"
        )

        if parent_child is not None:

            show_dataframe(
                parent_child
            )

            parent_col = find_column(
                parent_child,
                ["parent_service"]
            )

            child_col = find_column(
                parent_child,
                ["child_service", "serviceName"]
            )

            parent_rate = find_column(
                parent_child,
                ["parent_anomaly_rate"]
            )

            child_rate = find_column(
                parent_child,
                ["child_anomaly_rate"]
            )

            if (
                parent_col and
                child_col and
                parent_rate and
                child_rate
            ):

                fig = px.scatter(
                    parent_child,
                    x=parent_rate,
                    y=child_rate,
                    hover_name=parent_col,
                    hover_data=[child_col],
                    title="Parent-child anomaly relationship"
                )

                dark_plot(fig)

            st.warning(
                "Observed co-occurrence does not demonstrate "
                "causal propagation."
            )

        else:

            show_missing(
                "Parent-child evidence is unavailable."
            )


# ============================================================================
# 14. BENCHMARK AND RESEARCH
# ============================================================================

elif page == "Benchmark & Research":

    page_header(
        "Benchmark & Research",
        "Evaluate root-cause localization and inspect experimental limitations."
    )

    summary = get_data(
        "benchmark_summary"
    )

    results = get_data(
        "benchmark_results"
    )

    coverage = get_data(
        "benchmark_coverage"
    )

    failures = get_data(
        "processing_failures"
    )

    if summary is not None:

        st.markdown(
            "### Benchmark configuration results"
        )

        show_dataframe(summary)

        metric_col = find_column(
            summary,
            ["top1_accuracy", "top1"]
        )

        top3_col = find_column(
            summary,
            ["top3_accuracy", "top3"]
        )

        config_col = find_column(
            summary,
            ["configuration", "config"]
        )

        if metric_col and top3_col and config_col:

            plot_data = summary.copy()

            plot_data[metric_col] = pd.to_numeric(
                plot_data[metric_col],
                errors="coerce"
            )

            plot_data[top3_col] = pd.to_numeric(
                plot_data[top3_col],
                errors="coerce"
            )

            plot_data = plot_data.dropna(
                subset=[metric_col, top3_col]
            )

            plot_data = plot_data.melt(
                id_vars=[config_col],
                value_vars=[metric_col, top3_col],
                var_name="metric",
                value_name="score"
            )

            fig = px.bar(
                plot_data,
                x=config_col,
                y="score",
                color="metric",
                barmode="group",
                title="Top-1 and Top-3 benchmark performance",
                color_discrete_sequence=[
                    "#56d8e8",
                    "#a78bfa"
                ]
            )

            fig.update_yaxes(
                tickformat=".0%"
            )

            dark_plot(fig)

    else:

        show_missing(
            "Benchmark summary is unavailable."
        )

    if results is not None:

        st.markdown(
            "### Per-incident benchmark results"
        )

        config_col = find_column(
            results,
            ["configuration", "config"]
        )

        if config_col:

            configs = sorted(
                results[config_col]
                .dropna()
                .astype(str)
                .unique()
            )

            selected_config = st.selectbox(
                "Benchmark configuration",
                ["All"] + configs,
                key="benchmark_config"
            )

            if selected_config != "All":

                results = results[
                    results[config_col].astype(str)
                    == selected_config
                ]

        show_dataframe(
            results,
            height=500
        )

    if coverage is not None:

        st.markdown(
            "### Evaluation coverage"
        )

        show_dataframe(
            coverage
        )

    if failures is not None:

        st.markdown(
            "### Processing failures"
        )

        show_dataframe(
            failures
        )

    st.markdown("---")

    st.markdown(
        "### Research questions"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">RQ1 — Telemetry fusion</div>
            <div class="panel-description">
                Does combining metrics, logs and traces improve
                root-cause localization compared with metrics-only
                analysis?
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">RQ2 — Dependency awareness</div>
            <div class="panel-description">
                Does service dependency evidence improve candidate
                ranking beyond correlation-based approaches?
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">RQ3 — Evidence grounding</div>
            <div class="panel-description">
                Can retrieval-grounded agent orchestration reduce
                unsupported recommendations while maintaining
                investigation quality?
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        "### Current benchmark findings"
    )

    st.warning("""
    The current 90-incident exploratory experiment reported:

    - Metrics-only Top-1: 14.44%
    - Metrics + logs Top-1: 13.33%
    - All-channel Top-1: 3.33%
    - Metrics-only Top-3: 50.00%
    - Metrics + logs Top-3: 37.78%
    - All-channel Top-3: 26.67%

    Adding telemetry channels did not automatically improve ranking.
    These results are exploratory outputs from the current scoring
    pipeline, not evidence of generalization to unseen incidents.
    """)

    st.markdown(
        "### Experimental limitations"
    )

    limitations = [
        "The evaluated incidents share only five ground-truth service labels.",
        "Fault scenarios should be grouped appropriately during validation.",
        "Service-name mismatches require explicit identity validation.",
        "Correlation and dependency relationships do not prove causality.",
        "Anomaly scores are not calibrated probabilities.",
        "An untouched grouped test set is needed before generalization claims."
    ]

    for item in limitations:

        st.markdown(
            f"- {item}"
        )


# ============================================================================
# 15. SYSTEM ARCHITECTURE
# ============================================================================

elif page == "System Architecture":

    page_header(
        "System Architecture",
        "Evidence-first architecture for software reliability investigation."
    )

    architecture = [

        (
            "01",
            "TELEMETRY INGESTION",
            "Metrics • Logs • Distributed traces",
            "IMPLEMENTED RESEARCH DATA"
        ),

        (
            "02",
            "DATA VALIDATION",
            "Schema checks • Timestamp normalization • Service identity",
            "RESEARCH PIPELINE"
        ),

        (
            "03",
            "ANOMALY DETECTION",
            "Robust statistics • Operation-level analysis • Temporal patterns",
            "RESEARCH PIPELINE"
        ),

        (
            "04",
            "EVIDENCE FUSION",
            "Cross-channel evidence • Service ranking • Dependency evidence",
            "EXPERIMENTAL"
        ),

        (
            "05",
            "ROOT CAUSE INVESTIGATION",
            "Candidate ranking • Evidence explanation • Confidence assessment",
            "EXPERIMENTAL"
        ),

        (
            "06",
            "RETRIEVAL & AGENT ORCHESTRATION",
            "Technical documentation • Runbooks • Typed agent workflows",
            "PLANNED EXTENSION"
        ),

        (
            "07",
            "REMEDIATION PROPOSAL",
            "Suggested changes • Risk assessment • Approval requirement",
            "PLANNED EXTENSION"
        ),

        (
            "08",
            "VALIDATION & AUDIT",
            "Sandbox tests • Regression checks • Human approval • Audit trail",
            "PLANNED EXTENSION"
        )
    ]

    for number, title, description, status in architecture:

        st.markdown(f"""
        <div class="panel" style="
            display:flex;
            align-items:center;
            gap:18px;
            flex-wrap:wrap;">

            <div style="
                font-family:'DM Mono';
                font-size:25px;
                font-weight:500;
                color:#56d8e8;
                min-width:38px;">
                {number}
            </div>

            <div style="flex:1;min-width:200px;">
                <div class="panel-title">
                    {title}
                </div>

                <div class="panel-description">
                    {description}
                </div>
            </div>

            <div style="
                font-family:'DM Mono';
                font-size:9px;
                letter-spacing:1px;
                color:#56d8e8;
                border:1px solid #34516e;
                padding:6px 9px;
                border-radius:7px;">
                {status}
            </div>

        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        "### Design principles"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Deterministic evidence</div>
            <div class="panel-description">
                • Statistical detectors produce measurable signals.<br>
                • Typed schemas constrain data exchange.<br>
                • Benchmark metrics evaluate ranking performance.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Controlled autonomy</div>
            <div class="panel-description">
                • Agents investigate and propose.<br>
                • Remediation requires isolated validation.<br>
                • Production actions require human approval.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "This dashboard visualizes available research artifacts. "
        "It does not claim that planned LangGraph agents, RAG services, "
        "FastAPI endpoints or sandbox remediation are already operational."
    )


# ============================================================================
# 16. ARTIFACT REGISTRY
# ============================================================================

elif page == "Artifact Registry":

    page_header(
        "Artifact Registry",
        "Inspect the research outputs detected in the processed data directory."
    )

    registry = available_artifacts()
    missing = missing_artifacts()

    present = len(registry)
    absent = len(missing)
    total = len(ARTIFACTS)

    c1, c2, c3 = st.columns(3)

    with c1:

        metric_card(
            "REGISTERED",
            str(total),
            "Expected artifact names"
        )

    with c2:

        metric_card(
            "AVAILABLE",
            str(present),
            "Files detected"
        )

    with c3:

        metric_card(
            "NOT FOUND",
            str(absent),
            "Files not detected"
        )

    section_header(
        "AVAILABLE ARTIFACTS"
    )

    if not registry.empty:

        show_dataframe(
            registry,
            height=450
        )

    else:

        show_missing(
            "No registered artifacts were detected."
        )

    section_header(
        "MISSING ARTIFACTS"
    )

    if not missing.empty:

        show_dataframe(
            missing,
            height=350
        )

    else:

        st.success(
            "All registered artifacts are available."
        )

    st.markdown(
        "### Data management"
    )

    st.markdown("""
    <div class="panel">
        <div class="panel-title">Read-only research storage</div>
        <div class="panel-description">
            FAULTLINE AI reads CSV research artifacts from the processed
            directory. It does not modify, overwrite or delete the
            underlying research outputs.
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button(
        "Refresh artifact cache",
        key="refresh_artifact_cache"
    ):

        load_artifact.clear()

        st.success(
            "Artifact cache cleared. The next page rerun will reload the files."
        )


# ============================================================================
# 17. FOOTER
# ============================================================================

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    padding:22px 0 12px 0;
    color:#8494aa;
    font-size:10px;
    letter-spacing:1.2px;
    line-height:2;">

    <span style="color:#56d8e8;font-weight:700;">
        FAULTLINE AI
    </span>

    &nbsp; | &nbsp;
    AUTONOMOUS SOFTWARE RELIABILITY ENGINEERING

    <br>

    Research prototype • Evidence-grounded analysis • Human-controlled remediation

</div>
""", unsafe_allow_html=True)
