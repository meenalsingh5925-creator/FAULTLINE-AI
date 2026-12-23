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
# 2. GLOBAL THEME
# ============================================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #080b12;
    --surface: #101725;
    --surface2: #151f31;
    --surface3: #1a2940;
    --border: #293b55;
    --text: #edf3ff;
    --muted: #9aaac0;
    --cyan: #56d8e8;
    --blue: #638bff;
    --purple: #a78bfa;
    --red: #ff647c;
    --green: #4adea2;
    --amber: #f5bd61;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 8% 0%, rgba(55, 111, 205, 0.17), transparent 34%),
        radial-gradient(ellipse at 95% 8%, rgba(134, 83, 205, 0.13), transparent 32%),
        radial-gradient(ellipse at 50% 100%, rgba(28, 91, 120, 0.08), transparent 42%),
        var(--bg);
    color: var(--text);
}

[data-testid="stAppViewContainer"] {
    background: transparent;
}

[data-testid="stHeader"] {
    background: rgba(8, 11, 18, 0.92);
}

[data-testid="stToolbar"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background:
        linear-gradient(180deg, #0c1422 0%, #090f1a 100%);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--text);
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: var(--muted);
}

/* Main content */

.block-container {
    padding-top: 2.1rem;
    padding-bottom: 3rem;
    max-width: 1600px;
}

h1, h2, h3, h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text) !important;
}

p, label, li {
    color: var(--text);
}

small {
    color: var(--muted);
}

/* Page headers */

.page-header {
    position: relative;
    overflow: hidden;
    padding: 25px 30px;
    margin-bottom: 24px;
    border: 1px solid #304764;
    border-radius: 18px;
    background:
        radial-gradient(circle at 90% 10%, rgba(86,216,232,0.12), transparent 32%),
        linear-gradient(115deg, #172941, #111a2b 65%, #171a35);
    box-shadow: 0 12px 35px rgba(0,0,0,0.18);
}

.page-header::after {
    content: "";
    position: absolute;
    right: -60px;
    bottom: -100px;
    width: 260px;
    height: 260px;
    border: 1px solid rgba(86,216,232,0.10);
    border-radius: 50%;
    box-shadow:
        0 0 0 25px rgba(86,216,232,0.025),
        0 0 0 50px rgba(86,216,232,0.02);
}

.page-kicker {
    color: var(--cyan);
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 3px;
    margin-bottom: 9px;
    text-transform: uppercase;
}

.page-title {
    color: #f4f7ff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(27px, 3.5vw, 39px);
    font-weight: 700;
    letter-spacing: -1.2px;
    line-height: 1.15;
}

.page-description {
    color: #b4c2d6;
    font-size: 13px;
    line-height: 1.7;
    max-width: 900px;
    margin-top: 10px;
}

/* Main hero */

.hero {
    padding: 34px;
    border: 1px solid #304764;
    border-radius: 20px;
    background:
        radial-gradient(circle at 90% 15%, rgba(86,216,232,0.14), transparent 30%),
        linear-gradient(120deg, #172c47, #111a2d 65%, #171a35);
    margin-bottom: 25px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 15px 40px rgba(0,0,0,0.18);
}

.hero-kicker {
    font-family: 'DM Mono', monospace;
    color: var(--cyan);
    font-size: 11px;
    letter-spacing: 3px;
    margin-bottom: 13px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(34px, 5vw, 54px);
    font-weight: 700;
    letter-spacing: -2px;
    line-height: 1.08;
    color: #f5f8ff;
}

.hero-description {
    color: #b4c2d6;
    max-width: 780px;
    line-height: 1.75;
    font-size: 14px;
    margin-top: 14px;
}

/* Sections */

.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 2.5px;
    color: var(--cyan);
    margin: 27px 0 12px 0;
    text-transform: uppercase;
}

.small-muted {
    color: #9aaac0 !important;
    font-size: 12px;
    line-height: 1.6;
}

.panel {
    background: linear-gradient(145deg, #121e30, #0e1623);
    border: 1px solid #293b55;
    border-radius: 15px;
    padding: 19px;
    margin-bottom: 15px;
}

.panel-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 17px;
    font-weight: 600;
    color: #edf3ff;
    margin-bottom: 7px;
}

/* Metric cards */

.metric-card {
    background:
        radial-gradient(circle at 100% 0%, rgba(86,216,232,0.08), transparent 45%),
        linear-gradient(145deg, #142238, #0e1623);
    border: 1px solid #2b405c;
    border-radius: 15px;
    padding: 19px 20px;
    min-height: 116px;
    box-shadow: 0 7px 20px rgba(0,0,0,0.12);
}

.metric-label {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 1.5px;
    color: #9aacc5;
    text-transform: uppercase;
}

.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 29px;
    font-weight: 700;
    color: #f2f6ff;
    margin-top: 9px;
}

.metric-caption {
    font-size: 11px;
    color: #93a5bd;
    margin-top: 5px;
}

/* Status chip */

.status-chip {
    display: inline-block;
    padding: 6px 11px;
    border: 1px solid #276456;
    background: rgba(74, 222, 162, 0.09);
    border-radius: 30px;
    color: #63e6b1 !important;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 1px;
}

/* CRITICAL: readable alerts and message boxes */

div[data-testid="stAlert"] {
    background: #17263a !important;
    border: 1px solid #35516f !important;
    border-left: 4px solid var(--cyan) !important;
    border-radius: 12px !important;
    color: #f0f5ff !important;
    padding: 12px 15px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div,
div[data-testid="stAlert"] li {
    color: #edf3ff !important;
    opacity: 1 !important;
}

div[data-testid="stAlert"][data-kind="info"] {
    background: #14283a !important;
}

div[data-testid="stAlert"][data-kind="success"] {
    background: #123027 !important;
    border-color: #286b55 !important;
    border-left-color: var(--green) !important;
}

div[data-testid="stAlert"][data-kind="warning"] {
    background: #302719 !important;
    border-color: #70552d !important;
    border-left-color: var(--amber) !important;
}

div[data-testid="stAlert"][data-kind="error"] {
    background: #321c29 !important;
    border-color: #754052 !important;
    border-left-color: var(--red) !important;
}

/* Dataframes and tables */

[data-testid="stDataFrame"] {
    background: #101725 !important;
    border: 1px solid #2b405c !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

[data-testid="stTable"] {
    background: #101725 !important;
    border: 1px solid #2b405c !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

[data-testid="stTable"] table {
    background: #101725 !important;
    color: #edf3ff !important;
}

[data-testid="stTable"] th {
    background: #1b2a40 !important;
    color: #56d8e8 !important;
}

[data-testid="stTable"] td {
    background: #101725 !important;
    color: #edf3ff !important;
    border-color: #293b55 !important;
}

/* Tabs */

button[data-baseweb="tab"] {
    color: #a9b8cc !important;
    background: transparent !important;
    font-weight: 600 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #56d8e8 !important;
    border-bottom-color: #56d8e8 !important;
}

div[data-baseweb="tab-panel"] {
    padding-top: 18px;
}

/* Inputs and select boxes */

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    background: #142034 !important;
    border-color: #344a68 !important;
    color: #edf3ff !important;
}

div[data-baseweb="select"] *,
div[data-baseweb="input"] *,
div[data-baseweb="textarea"] * {
    color: #edf3ff !important;
}

[data-baseweb="popover"] {
    background: #142034 !important;
}

[data-baseweb="menu"] {
    background: #142034 !important;
}

[data-baseweb="menu"] li {
    color: #edf3ff !important;
}

/* Buttons */

.stButton > button {
    border: 1px solid #3c608a;
    background: linear-gradient(100deg, #244e83, #394c92);
    color: #ffffff !important;
    border-radius: 9px;
    padding: 8px 16px;
    font-weight: 600;
}

.stButton > button:hover {
    border-color: var(--cyan);
    color: #ffffff !important;
    box-shadow: 0 0 14px rgba(86,216,232,0.12);
}

/* Expanders */

[data-testid="stExpander"] {
    background: #111b2b !important;
    border: 1px solid #293b55 !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] summary {
    color: #edf3ff !important;
}

/* Radio controls */

[data-testid="stRadio"] label {
    color: #e8edf7 !important;
}

/* Dividers */

hr {
    border-color: #293b55 !important;
}

/* Footer */

footer {
    visibility: hidden;
}

/* Scrollbar */

::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: #0b111d;
}

::-webkit-scrollbar-thumb {
    background: #314663;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================================
# 3. DATA DIRECTORY AND ARTIFACT REGISTRY
# ============================================================================

def locate_data_directory():

    candidates = [
        Path("FAULTLINE_DATA/processed"),
        Path("/content/FAULTLINE_DATA/processed"),
        Path("data/processed"),
        Path("processed"),
        Path("artifacts")
    ]

    for path in candidates:
        if path.exists() and path.is_dir():
            return path

    return candidates[0]


DATA_DIR = locate_data_directory()


ARTIFACTS = {
    "benchmark_results": "step54_incident_level_results.csv",
    "benchmark_summary": "step54_benchmark_summary.csv",
    "benchmark_coverage": "step54_evaluation_coverage.csv",
    "processing_failures": "step54_processing_failures.csv",

    "master_metric_anomalies": "master_metric_anomalies.csv",
    "master_metric_summary": "master_metric_summary.csv",

    "master_log_templates": "master_log_templates.csv",
    "master_log_summary": "master_log_template_summary.csv",
    "master_log_windows": "master_log_windows.csv",
    "master_log_temporal_summary": "master_log_temporal_summary.csv",
    "master_log_anomaly_events": "master_log_anomaly_events.csv",

    "master_trace_anomalies": "master_trace_anomalies.csv",
    "master_trace_summary": "master_trace_summary.csv",
    "master_trace_dependencies": "master_trace_dependencies.csv",

    "multi_signal_ranking": "master_multi_signal_ranking.csv",

    "metric_ranking": "step53_metric_service_ranking.csv",
    "trace_ranking": "step53_trace_service_ranking.csv",
    "calibrated_metric_summary": "step53_calibrated_metric_summary.csv",
    "detector_comparison": "step53_detector_comparison.csv",

    "operation_trace_audit": "step54_8_operation_trace_audit.csv",
    "operation_trace_ranking": "step54_8_operation_normalized_trace_ranking.csv",

    "temporal_trace_windows": "step54_9_trace_temporal_windows.csv",
    "temporal_trace_summary": "step54_9_trace_temporal_summary.csv",
    "parent_child_evidence": "step54_9_parent_child_evidence.csv",

    "fusion_ranking": "three_channel_root_cause_ranking.csv",
    "fusion_evidence": "three_channel_evidence_fusion.csv",
    "graph_ranking": "graph_enhanced_root_cause_ranking.csv",
    "root_cause_candidates": "root_cause_candidate_ranking.csv",
    "root_cause_explanations": "root_cause_explanations_v2.csv",

    "service_metric_evidence": "service_metric_evidence.csv",
    "service_evidence_summary": "service_evidence_summary.csv",
    "service_trace_evidence": "service_trace_evidence.csv",
    "service_graph_features": "service_graph_features.csv",
    "dependency_edges": "dependency_graph_edges.csv",

    "trace_temporal_summary": "step54_9_trace_temporal_summary.csv",
    "trace_temporal_windows": "step54_9_trace_temporal_windows.csv"
}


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

    if not filename:
        return None

    return load_artifact(filename)


def first_existing(*keys):

    for key in keys:

        data = get_data(key)

        if data is not None and not data.empty:
            return data

    return None


def available_artifacts():

    available = []

    for key, filename in ARTIFACTS.items():

        path = DATA_DIR / filename

        if path.exists():

            available.append({
                "artifact": key,
                "filename": filename,
                "size_kb": round(path.stat().st_size / 1024, 2)
            })

    return pd.DataFrame(available)


def find_column(df, possibilities):

    if df is None:
        return None

    lookup = {
        str(column).lower(): column
        for column in df.columns
    }

    for name in possibilities:

        if name.lower() in lookup:
            return lookup[name.lower()]

    return None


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


# ============================================================================
# 4. REUSABLE UI COMPONENTS
# ============================================================================

def page_header(title, description, kicker="FAULTLINE AI / RESEARCH MODULE"):

    st.markdown(f"""
    <div class="page-header">
        <div class="page-kicker">{kicker}</div>
        <div class="page-title">{title}</div>
        <div class="page-description">{description}</div>
    </div>
    """, unsafe_allow_html=True)


def metric_card(label, value, caption=""):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def section_header(title, subtitle=None):

    st.markdown(
        f'<div class="section-label">{title}</div>',
        unsafe_allow_html=True
    )

    if subtitle:

        st.markdown(
            f'<div class="small-muted">{subtitle}</div>',
            unsafe_allow_html=True
        )


def show_missing(message):

    st.info(
        message +
        " Run the corresponding research pipeline step and place "
        "its CSV output in the processed directory."
    )


def show_dataframe(df, height=350):

    if df is None or df.empty:

        st.info("No data available for this section.")
        return

    display = df.copy()

    # Prevent extremely wide dataframes from becoming unusable.
    display = display.replace([np.inf, -np.inf], np.nan)

    try:

        styled = (
            display.style
            .set_properties(**{
                "background-color": "#101725",
                "color": "#edf3ff",
                "border-color": "#293b55"
            })
            .set_table_styles([
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#1b2a40"),
                        ("color", "#56d8e8"),
                        ("border-color", "#344a68"),
                        ("font-weight", "600")
                    ]
                },
                {
                    "selector": "td",
                    "props": [
                        ("background-color", "#101725"),
                        ("color", "#edf3ff"),
                        ("border-color", "#293b55")
                    ]
                }
            ])
        )

        st.dataframe(
            styled,
            use_container_width=True,
            height=height,
            hide_index=True
        )

    except Exception:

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
        plot_bgcolor="rgba(10,16,27,0.35)",
        font=dict(
            family="Inter",
            color="#dce7f7",
            size=11
        ),
        margin=dict(l=20, r=20, t=55, b=25),
        height=height,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0
        ),
        hoverlabel=dict(
            bgcolor="#17263a",
            font_color="#f1f5ff",
            bordercolor="#56d8e8"
        )
    )

    fig.update_xaxes(
        gridcolor="rgba(120,150,190,0.12)",
        zerolinecolor="rgba(120,150,190,0.2)"
    )

    fig.update_yaxes(
        gridcolor="rgba(120,150,190,0.12)",
        zerolinecolor="rgba(120,150,190,0.2)"
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo": False,
            "responsive": True,
            "scrollZoom": True
        }
    )


# ============================================================================
# 5. ADVANCED SERVICE DEPENDENCY NETWORK
# ============================================================================

def dependency_network(df):

    if df is None or df.empty:

        show_missing("No dependency graph data is available.")
        return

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
            "calls",
            "count",
            "call_count",
            "total_calls",
            "edge_weight"
        ]
    )

    if source_col is None or target_col is None:

        st.warning(
            "The dependency file does not contain recognizable "
            "source and target service columns."
        )

        show_dataframe(df)
        return

    edges = df[[source_col, target_col]].copy()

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
        (edges["target"] != "")
    ]

    edges = edges[
        edges["source"] != edges["target"]
    ]

    if edges.empty:

        st.warning("No valid dependency relationships were found.")
        return

    # Combine duplicate edges.
    edges = (
        edges.groupby(["source", "target"], as_index=False)
        ["weight"].sum()
    )

    nodes = sorted(
        set(edges["source"]).union(set(edges["target"]))
    )

    node_count = len(nodes)

    if node_count < 2:

        st.warning("At least two connected services are required.")
        return

    # Deterministic circular layout.
    # This avoids adding an external graph dependency.
    radius = 1.0

    positions = {}

    for index, node in enumerate(nodes):

        angle = (
            2 * math.pi * index / node_count
        ) - math.pi / 2

        positions[node] = (
            radius * math.cos(angle),
            radius * math.sin(angle)
        )

    # Calculate degree and weighted degree.
    degree = {node: 0 for node in nodes}
    weighted_degree = {node: 0 for node in nodes}

    for _, edge in edges.iterrows():

        source = edge["source"]
        target = edge["target"]
        weight = float(edge["weight"])

        degree[source] += 1
        degree[target] += 1

        weighted_degree[source] += weight
        weighted_degree[target] += weight

    max_weight = max(
        edges["weight"].max(),
        1
    )

    max_degree = max(
        max(degree.values()),
        1
    )

    fig = go.Figure()

    # Draw dependency edges.
    for _, edge in edges.iterrows():

        source = edge["source"]
        target = edge["target"]
        weight = float(edge["weight"])

        x0, y0 = positions[source]
        x1, y1 = positions[target]

        # Arrow position slightly before the target node.
        dx = x1 - x0
        dy = y1 - y0

        length = math.sqrt(dx * dx + dy * dy)

        if length == 0:
            continue

        ux = dx / length
        uy = dy / length

        arrow_x = x1 - ux * 0.13
        arrow_y = y1 - uy * 0.13

        line_width = (
            1.2 +
            5.0 * (weight / max_weight)
        )

        fig.add_trace(
            go.Scatter(
                x=[x0, x1],
                y=[y0, y1],
                mode="lines",
                line=dict(
                    color="rgba(86,216,232,0.48)",
                    width=line_width
                ),
                hoverinfo="text",
                text=(
                    f"{source} → {target}<br>"
                    f"Observed calls: {weight:,.0f}"
                ),
                showlegend=False
            )
        )

        fig.add_annotation(
            x=arrow_x,
            y=arrow_y,
            ax=x0,
            ay=y0,
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            text="",
            showarrow=True,
            arrowhead=3,
            arrowsize=1.1,
            arrowwidth=max(1, line_width * 0.55),
            arrowcolor="rgba(86,216,232,0.75)"
        )

    # Draw service nodes.
    node_x = [positions[node][0] for node in nodes]
    node_y = [positions[node][1] for node in nodes]

    node_sizes = [
        22 + 18 * (degree[node] / max_degree)
        for node in nodes
    ]

    node_colors = [
        weighted_degree[node]
        for node in nodes
    ]

    hover_text = [
        (
            f"<b>{node}</b><br>"
            f"Connections: {degree[node]}<br>"
            f"Weighted connections: {weighted_degree[node]:,.0f}"
        )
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
                color="#eaf3ff",
                size=11,
                family="Inter"
            ),
            hovertext=hover_text,
            hoverinfo="text",
            marker=dict(
                size=node_sizes,
                color=node_colors,
                colorscale="Teal",
                showscale=True,
                colorbar=dict(
                    title="Weighted<br>connections",
                    tickfont=dict(color="#cbd5e1"),
                    titlefont=dict(color="#cbd5e1")
                ),
                line=dict(
                    color="#b9f4ff",
                    width=1.5
                ),
                opacity=0.95
            ),
            showlegend=False
        )
    )

    fig.update_layout(
        title={
            "text": "Interactive Service Dependency Network",
            "x": 0.02,
            "font": {
                "size": 18,
                "color": "#edf3ff"
            }
        },
        height=650,
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(8,13,23,0.55)",
        font=dict(
            color="#edf3ff",
            family="Inter"
        ),
        margin=dict(l=20, r=20, t=65, b=20),
        hoverlabel=dict(
            bgcolor="#17263a",
            font_color="#ffffff"
        ),
        xaxis=dict(
            visible=False,
            range=[-1.45, 1.45]
        ),
        yaxis=dict(
            visible=False,
            range=[-1.4, 1.4],
            scaleanchor="x",
            scaleratio=1
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo": False,
            "scrollZoom": True
        }
    )

    st.caption(
        "Arrow direction represents the observed parent-to-child "
        "dependency relationship. Edge thickness represents relative "
        "observed call volume. Node size represents connection count. "
        "These relationships are not proof of causal propagation."
    )

    st.markdown("#### Dependency edge inventory")

    show_dataframe(
        edges.sort_values(
            "weight",
            ascending=False
        ),
        350
    )


# ============================================================================
# 6. SIDEBAR NAVIGATION
# ============================================================================

with st.sidebar:

    st.markdown("""
    <div style="padding: 10px 0 22px 0;">
        <div style="
            font-family: 'DM Mono';
            font-size: 11px;
            letter-spacing: 3px;
            color: #56d8e8;">
            FRONTIER//26
        </div>

        <div style="
            font-family: 'Space Grotesk';
            font-size: 27px;
            font-weight: 700;
            color: #f1f5ff;
            margin-top: 5px;">
            FAULTLINE<span style="color:#56d8e8">.AI</span>
        </div>

        <div style="
            color: #9aaac0;
            font-size: 10px;
            letter-spacing: 1px;">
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

    st.caption(f"Data directory: {DATA_DIR}")


# ============================================================================
# 7. COMMAND CENTER
# ============================================================================

if page == "Command Center":

    st.markdown("""
    <div class="hero">
        <div class="hero-kicker">
            AUTONOMOUS SOFTWARE RELIABILITY ENGINEERING
        </div>

        <div class="hero-title">
            Understand failures.<br>
            Trace the evidence.
        </div>

        <div class="hero-description">
            FAULTLINE AI is a research-oriented incident investigation
            platform combining telemetry analysis, anomaly detection,
            service dependency evidence and benchmark-driven root cause
            evaluation.
        </div>

        <div style="margin-top:20px;">
            <span class="status-chip">RESEARCH PIPELINE</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    benchmark = get_data("benchmark_results")
    metric = get_data("master_metric_anomalies")
    trace = get_data("master_trace_anomalies")
    templates = get_data("master_log_templates")

    ranking = first_existing(
        "multi_signal_ranking",
        "operation_trace_ranking"
    )

    section_header(
        "SYSTEM SNAPSHOT",
        "Metrics reflect the research artifacts currently available."
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        cases = "—"

        if benchmark is not None:

            case_col = find_column(
                benchmark,
                ["case", "case_id"]
            )

            config_col = find_column(
                benchmark,
                ["configuration", "config"]
            )

            if case_col:

                selected = benchmark

                if config_col:

                    selected = benchmark[
                        benchmark[config_col].astype(str)
                        == "all_channels"
                    ]

                cases = format_number(
                    selected[case_col].nunique()
                )

        metric_card(
            "BENCHMARK INCIDENTS",
            cases,
            "All-channel configuration"
        )

    with c2:

        metric_card(
            "METRIC ANOMALIES",
            format_number(len(metric))
            if metric is not None else "—",
            "Available metric events"
        )

    with c3:

        metric_card(
            "TRACE ANOMALIES",
            format_number(len(trace))
            if trace is not None else "—",
            "Available trace events"
        )

    with c4:

        metric_card(
            "LOG TEMPLATES",
            format_number(len(templates))
            if templates is not None else "—",
            "Extracted templates"
        )

    section_header("CURRENT EVIDENCE RANKING")

    if ranking is not None:

        service_col = find_column(
            ranking,
            ["service", "serviceName", "service_name"]
        )

        score_col = find_column(
            ranking,
            [
                "operation_normalized_score",
                "fusion_score",
                "combined_score",
                "score",
                "rank_score"
            ]
        )

        if service_col and score_col:

            display = ranking.copy()

            display[score_col] = pd.to_numeric(
                display[score_col],
                errors="coerce"
            )

            display = (
                display.dropna(subset=[score_col])
                .sort_values(score_col, ascending=False)
                .head(10)
            )

            fig = px.bar(
                display,
                x=score_col,
                y=service_col,
                orientation="h",
                title="Available service evidence ranking",
                color=score_col,
                color_continuous_scale="Teal"
            )

            fig.update_layout(
                yaxis=dict(autorange="reversed")
            )

            dark_plot(fig)

            st.caption(
                "This chart displays the selected available artifact. "
                "Its score is not necessarily a probability or validated "
                "root-cause confidence."
            )

        else:

            show_dataframe(ranking.head(10))

    else:

        show_missing("No service ranking artifact found.")

    section_header("RESEARCH STATUS")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Evidence-driven analysis</div>
            <p class="small-muted">
                Deterministic telemetry processing is the evidence layer.
                Statistical anomaly scores and service relationships are
                investigative signals, not proof of causation.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Safe remediation philosophy</div>
            <p class="small-muted">
                Proposed changes require validation and human approval.
                This dashboard does not execute production remediation.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ============================================================================
# 8. INCIDENT INVESTIGATION
# ============================================================================

elif page == "Incident Investigation":

    page_header(
        "Incident Investigation",
        "Explore benchmark incidents and inspect available evidence "
        "for individual failure scenarios."
    )

    results = get_data("benchmark_results")

    if results is None:

        show_missing("Benchmark incident results are unavailable.")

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

        top1_col = find_column(results, ["top1"])
        top3_col = find_column(results, ["top3"])

        mrr_col = find_column(
            results,
            ["reciprocal_rank", "mrr"]
        )

        if not case_col:

            show_dataframe(results)

        else:

            cases = sorted(
                results[case_col]
                .dropna()
                .astype(str)
                .unique()
            )

            selected_case = st.selectbox(
                "Select incident",
                cases
            )

            incident = results[
                results[case_col].astype(str)
                == selected_case
            ].copy()

            st.markdown(f"### {selected_case}")

            if gt_col:

                st.markdown(
                    f"**Ground-truth service:** "
                    f"`{incident[gt_col].iloc[0]}`"
                )

            if config_col and rank_col:

                st.markdown("#### Configuration comparison")

                cols = st.columns(
                    min(4, len(incident))
                )

                for i, (_, row) in enumerate(
                    incident.iterrows()
                ):

                    with cols[i]:

                        metric_card(
                            str(row[config_col]).upper(),
                            f"Rank {safe_number(row[rank_col]):.0f}",
                            "Ground-truth service rank"
                        )

            display_cols = [
                c for c in [
                    case_col,
                    gt_col,
                    config_col,
                    "metric_services",
                    "log_services",
                    "trace_services",
                    "candidate_services",
                    "evaluated",
                    top1_col,
                    top3_col,
                    mrr_col,
                    rank_col
                ]
                if c and c in incident.columns
            ]

            show_dataframe(
                incident[display_cols]
                if display_cols else incident
            )

            st.markdown("#### Incident interpretation")

            if rank_col:

                ranks = pd.to_numeric(
                    incident[rank_col],
                    errors="coerce"
                )

                if ranks.notna().any():

                    best = ranks.min()

                    st.write(
                        f"The best ground-truth rank among the "
                        f"available configurations is **{best:.0f}**."
                    )

                    st.caption(
                        "A rank of 1 means the ground-truth service "
                        "was ranked first. Rankings are benchmark "
                        "outcomes, not proof of causality."
                    )


# ============================================================================
# 9. TELEMETRY INTELLIGENCE
# ============================================================================

elif page == "Telemetry Intelligence":

    page_header(
        "Telemetry Intelligence",
        "Investigate metrics, logs and multi-signal evidence "
        "across the available telemetry pipeline."
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Metrics",
        "Logs",
        "Multi-Signal Ranking",
        "Coverage"
    ])

    with tab1:

        section_header("METRIC ANOMALY EVIDENCE")

        metric_summary = first_existing(
            "master_metric_summary",
            "metric_ranking"
        )

        metric_events = get_data(
            "master_metric_anomalies"
        )

        if metric_summary is not None:

            show_dataframe(metric_summary, 400)

            service_col = find_column(
                metric_summary,
                ["service", "serviceName"]
            )

            score_col = find_column(
                metric_summary,
                [
                    "total_anomalies",
                    "anomalies",
                    "anomaly_count",
                    "max_anomaly_rate"
                ]
            )

            if service_col and score_col:

                chart_data = metric_summary.copy()

                chart_data[score_col] = pd.to_numeric(
                    chart_data[score_col],
                    errors="coerce"
                )

                chart_data = chart_data.dropna(
                    subset=[score_col]
                )

                fig = px.bar(
                    chart_data.sort_values(
                        score_col,
                        ascending=False
                    ),
                    x=service_col,
                    y=score_col,
                    color=score_col,
                    color_continuous_scale="Teal",
                    title="Metric evidence by service"
                )

                dark_plot(fig)

        elif metric_events is not None:

            show_dataframe(metric_events.head(500))

        else:

            show_missing("Metric artifacts unavailable.")

    with tab2:

        section_header("LOG INTELLIGENCE")

        log_summary = first_existing(
            "master_log_temporal_summary",
            "master_log_summary"
        )

        log_windows = get_data(
            "master_log_windows"
        )

        log_templates = get_data(
            "master_log_templates"
        )

        if log_summary is not None:

            st.markdown("#### Log temporal summary")
            show_dataframe(log_summary)

        if log_windows is not None:

            st.markdown("#### Temporal log windows")
            show_dataframe(log_windows.tail(300))

        if log_templates is not None:

            st.markdown("#### Log template inventory")
            show_dataframe(log_templates.head(300))

        if all(
            item is None
            for item in [
                log_summary,
                log_windows,
                log_templates
            ]
        ):

            show_missing("Log artifacts unavailable.")

    with tab3:

        section_header("MULTI-SIGNAL EVIDENCE FUSION")

        fusion = first_existing(
            "multi_signal_ranking",
            "fusion_evidence",
            "fusion_ranking"
        )

        if fusion is not None:

            show_dataframe(fusion)

            service_col = find_column(
                fusion,
                ["service", "serviceName"]
            )

            if service_col:

                score_cols = [
                    column
                    for column in fusion.columns
                    if any(
                        word in column.lower()
                        for word in [
                            "metric",
                            "log",
                            "trace",
                            "fusion",
                            "score"
                        ]
                    )
                    and pd.api.types.is_numeric_dtype(
                        fusion[column]
                    )
                ]

                if score_cols:

                    selected_score = st.selectbox(
                        "Evidence score to visualize",
                        score_cols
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
                        color=selected_score,
                        color_continuous_scale="Teal",
                        title=selected_score
                    )

                    fig.update_layout(
                        yaxis=dict(autorange="reversed")
                    )

                    dark_plot(fig)

        else:

            show_missing("Multi-signal ranking unavailable.")

    with tab4:

        section_header("TELEMETRY SERVICE COVERAGE")

        metric_services = get_data(
            "master_metric_summary"
        )

        trace_services = get_data(
            "master_trace_summary"
        )

        log_services = get_data(
            "master_log_temporal_summary"
        )

        coverage_rows = []

        for name, df in [
            ("Metrics", metric_services),
            ("Logs", log_services),
            ("Traces", trace_services)
        ]:

            if df is not None:

                col = find_column(
                    df,
                    ["service", "serviceName"]
                )

                count = (
                    df[col].nunique()
                    if col else len(df)
                )

                coverage_rows.append({
                    "channel": name,
                    "service_count": count
                })

        if coverage_rows:

            coverage_df = pd.DataFrame(
                coverage_rows
            )

            show_dataframe(coverage_df)

            fig = px.bar(
                coverage_df,
                x="channel",
                y="service_count",
                color="channel",
                title="Services represented in each telemetry channel"
            )

            dark_plot(fig)

        else:

            show_missing(
                "Telemetry coverage artifacts unavailable."
            )


# ============================================================================
# 10. ROOT CAUSE ANALYSIS
# ============================================================================

elif page == "Root Cause Analysis":

    page_header(
        "Root Cause Analysis",
        "Inspect candidate rankings, service dependencies and "
        "temporal propagation evidence."
    )

    tab1, tab2, tab3 = st.tabs([
        "Candidate Ranking",
        "Dependency Network",
        "Propagation"
    ])

    with tab1:

        ranking = first_existing(
            "fusion_ranking",
            "graph_ranking",
            "root_cause_candidates",
            "multi_signal_ranking"
        )

        if ranking is not None:

            show_dataframe(ranking)

            service_col = find_column(
                ranking,
                ["service", "serviceName"]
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

                chart = (
                    chart.dropna(subset=[score_col])
                    .sort_values(
                        score_col,
                        ascending=False
                    )
                )

                fig = px.bar(
                    chart,
                    x=score_col,
                    y=service_col,
                    orientation="h",
                    color=score_col,
                    color_continuous_scale="Teal",
                    title="Root-cause candidate ranking"
                )

                fig.update_layout(
                    yaxis=dict(autorange="reversed")
                )

                dark_plot(fig)

            st.warning(
                "Candidate rankings represent evidence-based "
                "hypotheses. They do not establish causal root cause."
            )

        else:

            show_missing(
                "Root-cause ranking artifacts unavailable."
            )

    with tab2:

        dependencies = first_existing(
            "dependency_edges",
            "master_trace_dependencies"
        )

        if dependencies is not None:

            dependency_network(dependencies)

        else:

            show_missing(
                "Dependency graph artifacts unavailable."
            )

    with tab3:

        propagation = get_data(
            "trace_temporal_summary"
        )

        if propagation is None:

            propagation = get_data(
                "temporal_trace_summary"
            )

        if propagation is not None:

            show_dataframe(propagation)

        else:

            show_missing(
                "Temporal propagation artifacts unavailable."
            )


# ============================================================================
# 11. TRACE FORENSICS
# ============================================================================

elif page == "Trace Forensics":

    page_header(
        "Trace Forensics",
        "Investigate operation-normalized latency, temporal patterns "
        "and parent-child service relationships."
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Trace Overview",
        "Operation Analysis",
        "Temporal Analysis",
        "Parent-Child Evidence"
    ])

    with tab1:

        summary = get_data(
            "master_trace_summary"
        )

        anomalies = get_data(
            "master_trace_anomalies"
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
                    "trace_anomaly_rate"
                ]
            )

            if service_col and anomaly_col:

                fig = px.bar(
                    summary,
                    x=service_col,
                    y=anomaly_col,
                    color=anomaly_col,
                    color_continuous_scale="Teal",
                    title="Trace anomaly evidence by service"
                )

                dark_plot(fig)

        if anomalies is not None:

            st.markdown("#### Trace anomaly records")
            show_dataframe(anomalies.head(500))

        if summary is None and anomalies is None:

            show_missing("Trace artifacts unavailable.")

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

            show_dataframe(operation_ranking)

        if operation_audit is not None:

            st.markdown(
                "#### Operation-level audit"
            )

            audit = operation_audit.copy()

            if "tail_severity" in audit.columns:

                audit["tail_severity"] = pd.to_numeric(
                    audit["tail_severity"],
                    errors="coerce"
                )

                audit = audit.sort_values(
                    "tail_severity",
                    ascending=False
                )

            show_dataframe(audit.head(500))

        if (
            operation_ranking is None
            and operation_audit is None
        ):

            show_missing(
                "Step 54.8 artifacts unavailable."
            )

        st.caption(
            "The 99th-percentile threshold used in Step 54.8 "
            "produces approximately 1% exceedances by construction. "
            "Its score should not be interpreted as validated "
            "RCA confidence."
        )

    with tab3:

        temporal_summary = get_data(
            "temporal_trace_summary"
        )

        temporal_windows = get_data(
            "temporal_trace_windows"
        )

        if temporal_summary is not None:

            st.markdown("#### Service temporal summary")
            show_dataframe(temporal_summary)

        if temporal_windows is not None:

            st.markdown("#### Temporal windows")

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
                    "Filter service",
                    ["All services"] + services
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
            temporal_summary is None
            and temporal_windows is None
        ):

            show_missing(
                "Step 54.9 temporal artifacts unavailable."
            )

    with tab4:

        parent_child = get_data(
            "parent_child_evidence"
        )

        if parent_child is not None:

            show_dataframe(parent_child)

            parent_col = find_column(
                parent_child,
                ["parent_service"]
            )

            child_col = find_column(
                parent_child,
                ["serviceName", "child_service"]
            )

            joint_col = find_column(
                parent_child,
                ["both_anomalous_rate"]
            )

            parent_rate_col = find_column(
                parent_child,
                ["parent_anomaly_rate"]
            )

            child_rate_col = find_column(
                parent_child,
                ["child_anomaly_rate"]
            )

            calls_col = find_column(
                parent_child,
                ["observed_calls"]
            )

            if (
                parent_col
                and child_col
                and joint_col
                and parent_rate_col
                and child_rate_col
            ):

                fig = px.scatter(
                    parent_child,
                    x=parent_rate_col,
                    y=child_rate_col,
                    size=calls_col if calls_col else None,
                    color=joint_col,
                    hover_name=parent_col,
                    hover_data=[child_col],
                    color_continuous_scale="Teal",
                    title="Parent-child anomaly relationship"
                )

                dark_plot(fig)

            st.warning(
                "Parent-child co-occurrence is association evidence, "
                "not proof that one service caused another service's anomaly."
            )

        else:

            show_missing(
                "Step 54.9 parent-child artifact unavailable."
            )


# ============================================================================
# 12. BENCHMARK AND RESEARCH
# ============================================================================

elif page == "Benchmark & Research":

    page_header(
        "Benchmark & Research",
        "Review multi-incident RCA evaluation, experimental comparisons "
        "and research limitations."
    )

    summary = get_data("benchmark_summary")
    results = get_data("benchmark_results")
    coverage = get_data("benchmark_coverage")
    failures = get_data("processing_failures")

    if summary is not None:

        st.markdown("### Benchmark configuration results")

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

            plot_data = summary.melt(
                id_vars=[config_col],
                value_vars=[
                    metric_col,
                    top3_col
                ],
                var_name="metric",
                value_name="score"
            )

            plot_data["score"] = pd.to_numeric(
                plot_data["score"],
                errors="coerce"
            )

            fig = px.bar(
                plot_data,
                x=config_col,
                y="score",
                color="metric",
                barmode="group",
                title="Top-1 and Top-3 benchmark performance"
            )

            fig.update_yaxes(
                tickformat=".0%"
            )

            dark_plot(fig)

    else:

        show_missing(
            "Benchmark summary unavailable."
        )

    if results is not None:

        st.markdown("### Per-incident benchmark results")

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
                ["All"] + configs
            )

            if selected_config != "All":

                results = results[
                    results[config_col].astype(str)
                    == selected_config
                ]

        show_dataframe(results, 500)

    if coverage is not None:

        st.markdown("### Evaluation coverage")
        show_dataframe(coverage)

    if failures is not None:

        st.markdown("### Processing failures")
        show_dataframe(failures)

    st.markdown("---")

    st.markdown("### Research questions")

    st.markdown("""
    **RQ1 — Multi-source telemetry**

    Does combining metrics, logs and traces improve root-cause
    localization compared with metrics-only analysis?

    **RQ2 — Dependency-aware localization**

    Does service dependency evidence improve candidate ranking
    beyond correlation-based approaches?

    **RQ3 — Evidence-grounded investigation**

    Can retrieval-grounded agent orchestration reduce unsupported
    recommendations while maintaining investigation quality?
    """)

    st.markdown("### Current benchmark findings")

    st.warning("""
    The current 90-incident experiment reported:

    - Metrics-only Top-1: 14.44%
    - Metrics + logs Top-1: 13.33%
    - All-channel Top-1: 3.33%
    - Metrics-only Top-3: 50.00%
    - Metrics + logs Top-3: 37.78%
    - All-channel Top-3: 26.67%

    These are exploratory results from the current scoring pipeline.
    They show that adding telemetry channels did not automatically
    improve ranking. The benchmark still needs group-aware validation
    and testing before generalization claims can be made.
    """)

    st.markdown("### Experimental limitations")

    st.markdown("""
    - Incidents share only five ground-truth service labels.
    - Fault scenarios must be grouped appropriately during splitting.
    - Service-name mismatches require explicit identity validation.
    - Correlation and dependency relationships do not prove causality.
    - Anomaly scores are not calibrated probabilities.
    - The 90-incident experiment must be evaluated on an untouched
      grouped test set before making generalization claims.
    """)


# ============================================================================
# 13. SYSTEM ARCHITECTURE
# ============================================================================

elif page == "System Architecture":

    page_header(
        "System Architecture",
        "Evidence-first architecture for autonomous reliability "
        "investigation and controlled remediation."
    )

    architecture = [
        (
            "01",
            "TELEMETRY INGESTION",
            "Metrics • Logs • Distributed traces",
            "DATA"
        ),
        (
            "02",
            "DATA VALIDATION",
            "Schema checks • Timestamp normalization • Service identity",
            "DATA"
        ),
        (
            "03",
            "ANOMALY DETECTION",
            "Robust statistics • Operation-level analysis • Temporal patterns",
            "ANALYTICS"
        ),
        (
            "04",
            "EVIDENCE FUSION",
            "Cross-channel evidence • Service ranking • Dependency graph",
            "ANALYTICS"
        ),
        (
            "05",
            "ROOT CAUSE INVESTIGATION",
            "Candidate ranking • Evidence explanation • Confidence assessment",
            "INVESTIGATION"
        ),
        (
            "06",
            "RETRIEVAL & AGENT ORCHESTRATION",
            "Technical documentation • Runbooks • Typed agent workflows",
            "PLANNED"
        ),
        (
            "07",
            "REMEDIATION PROPOSAL",
            "Suggested changes • Risk assessment • Approval requirement",
            "PLANNED"
        ),
        (
            "08",
            "VALIDATION & AUDIT",
            "Sandbox tests • Regression checks • Human approval • Audit trail",
            "PLANNED"
        )
    ]

    for number, title, description, status in architecture:

        if status == "PLANNED":

            status_color = "#f5bd61"

        elif status == "ANALYTICS":

            status_color = "#a78bfa"

        elif status == "INVESTIGATION":

            status_color = "#56d8e8"

        else:

            status_color = "#4adea2"

        st.markdown(f"""
        <div class="panel"
             style="display:flex; gap:18px; align-items:center;">

            <div style="
                font-family:'DM Mono';
                font-size:24px;
                color:#56d8e8;
                min-width:38px;">
                {number}
            </div>

            <div style="flex:1;">
                <div class="panel-title">{title}</div>
                <div class="small-muted">{description}</div>
            </div>

            <div style="
                font-family:'DM Mono';
                font-size:9px;
                letter-spacing:1px;
                color:{status_color};
                border:1px solid {status_color};
                border-radius:20px;
                padding:5px 9px;">
                {status}
            </div>

        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Design principles")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Deterministic evidence</div>
            <p class="small-muted">
                • Statistical detectors produce measurable signals.<br>
                • Typed schemas constrain data exchange.<br>
                • Benchmark metrics assess ranking performance.<br>
                • Evidence is retained for investigation.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Controlled autonomy</div>
            <p class="small-muted">
                • Agents investigate and propose.<br>
                • Remediation is validated in isolation.<br>
                • Production actions require human approval.<br>
                • Actions must be auditable.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "This dashboard visualizes available research artifacts. "
        "It does not imply that every planned agent, API, RAG or "
        "sandbox component is already implemented."
    )


# ============================================================================
# 14. ARTIFACT REGISTRY
# ============================================================================

elif page == "Artifact Registry":

    page_header(
        "Artifact Registry",
        "Inspect research outputs detected in the local processed "
        "data directory."
    )

    registry = available_artifacts()

    total = len(ARTIFACTS)
    present = len(registry)
    missing = total - present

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
            "MISSING",
            str(missing),
            "Not found in data directory"
        )

    section_header(
        "AVAILABLE ARTIFACTS",
        "Files detected in the processed directory."
    )

    if not registry.empty:

        show_dataframe(
            registry.sort_values(
                "artifact"
            ),
            500
        )

    else:

        st.warning(
            "No registered CSV artifacts were detected. "
            "Check the repository folder structure."
        )

    section_header(
        "MISSING ARTIFACTS",
        "Registered files that are not currently available."
    )

    available_names = (
        set(registry["filename"])
        if not registry.empty
        else set()
    )

    missing_rows = [
        {
            "artifact": key,
            "expected_filename": filename
        }
        for key, filename in ARTIFACTS.items()
        if filename not in available_names
    ]

    if missing_rows:

        show_dataframe(
            pd.DataFrame(missing_rows),
            400
        )

    else:

        st.success(
            "All registered artifact files are available."
        )

    st.markdown("### Data management")

    st.write(
        "The application reads CSV artifacts from the processed "
        "directory. It does not modify or overwrite research outputs."
    )

    if st.button("Refresh artifact cache"):

        load_artifact.clear()

        st.success(
            "Artifact cache cleared. Reload the page to refresh data."
        )


# ============================================================================
# 15. FOOTER
# ============================================================================

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    padding:22px 0 12px 0;
    color:#91a2b9;
    font-size:11px;
    letter-spacing:1px;">

    <span style="color:#56d8e8; font-weight:700;">
        FAULTLINE AI
    </span>

    &nbsp; | &nbsp;
    AUTONOMOUS SOFTWARE RELIABILITY ENGINEERING

    <br><br>

    Research prototype • Evidence-grounded analysis •
    Human-controlled remediation

</div>
""", unsafe_allow_html=True)
