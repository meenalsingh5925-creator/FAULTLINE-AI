# =============================================================================
# FAULTLINE AI | Research Reliability Intelligence Dashboard
# FRONTIER//26 | Evidence-first, research-oriented build
# =============================================================================

from pathlib import Path
import math
import json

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
  --bg:#080d16; --surface:#101a2a; --surface2:#142238; --border:#293d58;
  --text:#edf4ff; --muted:#9aabc2; --cyan:#56d8e8; --blue:#6b91ff;
  --purple:#ae91ff; --green:#55d6a4; --amber:#f4c16b; --red:#ff7188;
}
html, body, [class*="css"] { font-family:Inter,sans-serif; }
.stApp {
  background:
    radial-gradient(ellipse at 8% 0%,rgba(50,105,190,.16),transparent 34%),
    radial-gradient(ellipse at 95% 4%,rgba(139,83,204,.13),transparent 30%),
    #080d16;
  color:var(--text);
}
[data-testid="stHeader"] { background:rgba(8,13,22,.88); }
[data-testid="stSidebar"] {
  background:linear-gradient(180deg,#0c1523,#090f19);
  border-right:1px solid var(--border);
}
[data-testid="stSidebar"] * { color:var(--text); }
[data-testid="stMain"], [data-testid="stAppViewContainer"] { background:transparent; }
.main .block-container {
  max-width:1500px; padding-top:1.7rem; padding-bottom:3rem;
}
h1,h2,h3,h4 { font-family:'Space Grotesk',sans-serif !important; color:var(--text) !important; }
p, label, span, li { color:inherit; }
small { color:var(--muted); }
.hero {
  background:linear-gradient(115deg,rgba(21,48,78,.98),rgba(20,27,51,.98) 60%,rgba(39,27,64,.96));
  border:1px solid #385575; border-left:4px solid var(--cyan);
  border-radius:20px; padding:28px 32px; margin:0 0 24px 0;
  box-shadow:0 14px 42px rgba(0,0,0,.22); position:relative; overflow:hidden;
}
.hero:after {
  content:""; position:absolute; width:240px; height:240px; right:-80px; top:-120px;
  border:1px solid rgba(86,216,232,.18); border-radius:50%;
  box-shadow:0 0 0 28px rgba(86,216,232,.025),0 0 0 58px rgba(86,216,232,.02);
}
.hero-kicker,.eyebrow,.section-label {
  font-family:'DM Mono',monospace; text-transform:uppercase;
  letter-spacing:2px; font-size:10px; color:var(--cyan);
}
.hero-title { font:700 clamp(29px,4vw,45px)/1.12 'Space Grotesk',sans-serif; color:#f5f8ff; margin-top:10px; }
.hero-desc { color:#b5c4d8; max-width:850px; line-height:1.7; font-size:13px; margin-top:12px; }
.page-hero {
  background:linear-gradient(115deg,#142b45 0%,#17223b 58%,#282044 100%);
  border:1px solid #344d6c; border-left:4px solid var(--cyan);
  border-radius:16px; padding:20px 24px; margin-bottom:22px;
  box-shadow:0 9px 28px rgba(0,0,0,.19);
}
.page-hero .page-title { font:700 29px 'Space Grotesk',sans-serif; color:#f5f8ff; }
.page-hero .page-desc { color:#aebed2; font-size:12px; margin-top:6px; line-height:1.6; }
.section-label { margin:24px 0 10px; }
.metric-card {
  background:linear-gradient(145deg,#142238,#0e1725);
  border:1px solid #2c425f; border-radius:15px; padding:17px 19px; min-height:112px;
}
.metric-label { color:#9aacc4; font:10px 'DM Mono',monospace; letter-spacing:1.3px; text-transform:uppercase; }
.metric-value { color:#f3f7ff; font:700 28px 'Space Grotesk',sans-serif; margin-top:8px; }
.metric-caption { color:#879bb5; font-size:10px; margin-top:4px; }
.panel {
  background:linear-gradient(145deg,#111d2e,#0e1725);
  border:1px solid #293d58; border-radius:15px; padding:18px; margin-bottom:14px;
}
.panel-title { font:600 16px 'Space Grotesk',sans-serif; color:#eef4ff; margin-bottom:7px; }
.panel-copy { color:#9aabc2; font-size:12px; line-height:1.65; }
.status-chip {
  display:inline-block; padding:5px 10px; border-radius:30px;
  border:1px solid #28645b; background:rgba(85,214,164,.08);
  color:#65e2b3; font:10px 'DM Mono',monospace; letter-spacing:1px;
}
.small-muted { color:#93a5bd; font-size:11px; }
div[data-testid="stMetric"] {
  background:#111d2e; border:1px solid #293d58; border-radius:13px; padding:13px;
}
div[data-testid="stMetricLabel"] { color:#a8b9ce; }
div[data-testid="stMetricValue"] { color:#f3f7ff; }
/* Keep every Streamlit alert readable on the dark canvas. */
div[data-testid="stAlert"],
div[data-testid="stNotification"] {
  background:linear-gradient(120deg,#14243a,#111c2c) !important;
  border:1px solid #354c69 !important;
  border-left:4px solid var(--cyan) !important;
  border-radius:12px !important;
  color:#edf4ff !important;
  box-shadow:0 7px 22px rgba(0,0,0,.16) !important;
}
div[data-testid="stAlert"] *,
div[data-testid="stNotification"] * {
  color:#edf4ff !important;
}
div[data-testid="stAlert"] svg { fill:#56d8e8 !important; }
.stButton > button {
  background:linear-gradient(100deg,#245187,#394b91) !important;
  color:#fff !important; border:1px solid #45658e !important;
  border-radius:9px !important;
}
.stButton > button:hover { border-color:var(--cyan) !important; }
[data-testid="stDataFrame"] {
  border:1px solid #293d58; border-radius:12px; overflow:hidden;
}
[data-testid="stTabs"] button {
  color:#aebed2 !important;
}
[data-testid="stTabs"] button[aria-selected="true"] {
  color:var(--cyan) !important;
}
[data-testid="stSelectbox"] label,
[data-testid="stRadio"] label { color:#dce7f5 !important; }
hr { border-color:#293d58; }
footer { visibility:hidden; }
</style>
""",
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 3. DATA DIRECTORY AND ARTIFACT REGISTRY
# -----------------------------------------------------------------------------
def locate_data_directory():
    candidates = [
        Path("FAULTLINE_DATA/processed"),
        Path("/content/FAULTLINE_DATA/processed"),
        Path("data/processed"),
        Path("processed"),
        Path("artifacts"),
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
    "fusion_ranking": "three_channel_root_cause_ranking.csv",
    "fusion_evidence": "three_channel_evidence_fusion.csv",
    "graph_ranking": "graph_enhanced_root_cause_ranking.csv",
    "candidate_ranking": "root_cause_candidate_ranking.csv",
    "root_cause_explanations": "root_cause_explanations_v2.csv",

    "metric_ranking": "step53_metric_service_ranking.csv",
    "trace_ranking": "step53_trace_service_ranking.csv",
    "calibrated_metric_summary": "step53_calibrated_metric_summary.csv",
    "detector_comparison": "step53_detector_comparison.csv",

    "operation_trace_audit": "step54_8_operation_trace_audit.csv",
    "operation_trace_ranking": "step54_8_operation_normalized_trace_ranking.csv",

    "temporal_trace_windows": "step54_9_trace_temporal_windows.csv",
    "temporal_trace_summary": "step54_9_trace_temporal_summary.csv",
    "parent_child_evidence": "step54_9_parent_child_evidence.csv",

    "dependency_edges": "dependency_graph_edges.csv",
    "service_metric_evidence": "service_metric_evidence.csv",
    "service_evidence_summary": "service_evidence_summary.csv",
    "service_trace_evidence": "service_trace_evidence.csv",
    "service_graph_features": "service_graph_features.csv",
}


@st.cache_data(show_spinner=False)
def load_artifact(filename):
    path = DATA_DIR / filename
    if not path.exists():
        return None
    try:
        return pd.read_csv(path)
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
                "size_kb": round(path.stat().st_size / 1024, 2),
            })
    return pd.DataFrame(available)


def find_column(df, possibilities):
    if df is None:
        return None
    lookup = {str(c).lower(): c for c in df.columns}
    for name in possibilities:
        if name.lower() in lookup:
            return lookup[name.lower()]
    return None


def safe_number(value, default=0):
    try:
        if pd.isna(value):
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def format_number(value):
    try:
        return f"{float(value):,.0f}"
    except (TypeError, ValueError):
        return "—"


def metric_card(label, value, caption=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-caption">{caption}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_header(title, subtitle=None):
    st.markdown(
        f'<div class="section-label">{title}</div>',
        unsafe_allow_html=True,
    )
    if subtitle:
        st.markdown(
            f'<div class="small-muted">{subtitle}</div>',
            unsafe_allow_html=True,
        )


def page_header(title, subtitle, kicker="FAULTLINE AI / RESEARCH CONSOLE"):
    st.markdown(
        f"""
        <div class="page-hero">
            <div class="eyebrow">{kicker}</div>
            <div class="page-title">{title}</div>
            <div class="page-desc">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_missing(message):
    st.info(
        message
        + " Run the corresponding research pipeline step and place "
        "its CSV output in the processed directory."
    )


def show_dataframe(df, height=350):
    if df is None or df.empty:
        st.info("No data available for this section.")
        return
    st.dataframe(
        df,
        use_container_width=True,
        height=height,
        hide_index=True,
    )


def dark_plot(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#cbd5e1", size=11),
        margin=dict(l=15, r=15, t=45, b=15),
        height=height,
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    st.plotly_chart(fig, use_container_width=True)


def get_service_column(df):
    return find_column(
        df,
        ["service", "serviceName", "service_name", "container_name"],
    )


def get_score_column(df):
    return find_column(
        df,
        [
            "fusion_score",
            "operation_normalized_score",
            "combined_score",
            "final_score",
            "rank_score",
            "score",
        ],
    )


# -----------------------------------------------------------------------------
# 4. DEPENDENCY GRAPH
# -----------------------------------------------------------------------------
def make_dependency_graph(df):
    if df is None or df.empty:
        st.info("No dependency edges are available.")
        return

    source_col = find_column(
        df,
        ["parent_service", "source", "parent", "source_service"],
    )
    target_col = find_column(
        df,
        ["child_service", "target", "serviceName", "target_service"],
    )
    weight_col = find_column(
        df,
        ["observed_calls", "calls", "count", "weight"],
    )

    if source_col is None or target_col is None:
        st.warning(
            "The dependency artifact does not contain recognizable "
            "source and target service columns."
        )
        show_dataframe(df)
        return

    edges = df[[source_col, target_col]].copy()
    edges.columns = ["source", "target"]
    edges["source"] = edges["source"].astype(str)
    edges["target"] = edges["target"].astype(str)
    edges = edges.dropna().drop_duplicates()

    if weight_col:
        edges["weight"] = pd.to_numeric(
            df.loc[edges.index, weight_col],
            errors="coerce",
        ).fillna(1)
    else:
        edges["weight"] = 1

    if edges.empty:
        st.info("No valid dependency relationships were found.")
        return

    nodes = sorted(
        set(edges["source"]).union(set(edges["target"]))
    )
    count = len(nodes)

    angles = np.linspace(0, 2 * np.pi, count, endpoint=False)
    positions = {
        node: (
            float(np.cos(angle)),
            float(np.sin(angle)),
        )
        for node, angle in zip(nodes, angles)
    }

    fig = go.Figure()

    max_weight = max(float(edges["weight"].max()), 1.0)

    for _, edge in edges.iterrows():
        x0, y0 = positions[edge["source"]]
        x1, y1 = positions[edge["target"]]
        width = 1 + 3 * float(edge["weight"]) / max_weight

        fig.add_trace(
            go.Scatter(
                x=[x0, x1],
                y=[y0, y1],
                mode="lines",
                line=dict(
                    color="rgba(86,216,232,0.40)",
                    width=width,
                ),
                hoverinfo="text",
                text=(
                    f"{edge['source']} → {edge['target']}<br>"
                    f"Observed weight: {edge['weight']}"
                ),
                showlegend=False,
            )
        )

    node_x = [positions[node][0] for node in nodes]
    node_y = [positions[node][1] for node in nodes]

    fig.add_trace(
        go.Scatter(
            x=node_x,
            y=node_y,
            mode="markers+text",
            text=nodes,
            textposition="bottom center",
            marker=dict(
                size=23,
                color="#263e66",
                line=dict(color="#56d8e8", width=2),
            ),
            hovertemplate="%{text}<extra>Service</extra>",
            showlegend=False,
        )
    )

    fig.update_layout(
        title="Observed service dependency network",
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        showlegend=False,
    )
    dark_plot(fig, height=520)

    st.caption(
        "Edges represent observed parent-child relationships in the "
        "available trace artifact. They do not establish causal direction."
    )


# -----------------------------------------------------------------------------
# 5. SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div style="padding:10px 0 22px 0;">
            <div style="
                font-family:'DM Mono';
                font-size:11px;
                letter-spacing:3px;
                color:#56d8e8;">
                FRONTIER//26
            </div>
            <div style="
                font-family:'Space Grotesk';
                font-size:27px;
                font-weight:700;
                color:#f1f5ff;
                margin-top:5px;">
                FAULTLINE<span style="color:#56d8e8">.AI</span>
            </div>
            <div style="
                color:#8292a9;
                font-size:10px;
                letter-spacing:1px;">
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
        '<div class="small-muted">RESEARCH BUILD</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<span class="status-chip">LOCAL ARTIFACT MODE</span>',
        unsafe_allow_html=True,
    )
    st.caption(f"Data directory: {DATA_DIR}")


# -----------------------------------------------------------------------------
# 6. COMMAND CENTER
# -----------------------------------------------------------------------------
if page == "Command Center":

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">
                AUTONOMOUS SOFTWARE RELIABILITY ENGINEERING
            </div>
            <div class="hero-title">
                Understand failures.<br>Trace the evidence.
            </div>
            <div class="hero-desc">
                FAULTLINE AI is a research-oriented incident investigation
                platform combining telemetry analysis, anomaly detection,
                service dependency evidence and benchmark-driven root cause
                evaluation.
            </div>
            <div style="margin-top:20px;">
                <span class="status-chip">RESEARCH PIPELINE</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    benchmark = get_data("benchmark_results")
    metric = get_data("master_metric_anomalies")
    trace = get_data("master_trace_anomalies")
    templates = get_data("master_log_templates")

    ranking = first_existing(
        "multi_signal_ranking",
        "operation_trace_ranking",
        "fusion_ranking",
    )

    section_header(
        "SYSTEM SNAPSHOT",
        "Metrics reflect the locally available research artifacts.",
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        case_col = find_column(
            benchmark,
            ["case", "case_id", "incident_id"],
        )
        config_col = find_column(
            benchmark,
            ["configuration", "config"],
        )

        if benchmark is not None and case_col:
            selected = benchmark
            if config_col:
                selected = benchmark[
                    benchmark[config_col].astype(str) == "all_channels"
                ]
            cases = selected[case_col].nunique()
            metric_card(
                "BENCHMARK INCIDENTS",
                format_number(cases),
                "All-channel configuration",
            )
        else:
            metric_card(
                "BENCHMARK INCIDENTS",
                "—",
                "Artifact unavailable",
            )

    with c2:
        metric_card(
            "METRIC ANOMALIES",
            format_number(len(metric)) if metric is not None else "—",
            "Available metric events",
        )

    with c3:
        metric_card(
            "TRACE ANOMALIES",
            format_number(len(trace)) if trace is not None else "—",
            "Available trace events",
        )

    with c4:
        metric_card(
            "LOG TEMPLATES",
            format_number(len(templates)) if templates is not None else "—",
            "Extracted templates",
        )

    section_header("CURRENT EVIDENCE RANKING")

    if ranking is not None:
        service_col = get_service_column(ranking)
        score_col = get_score_column(ranking)

        if service_col and score_col:
            display = ranking.copy()
            display[score_col] = pd.to_numeric(
                display[score_col],
                errors="coerce",
            )
            display = display.dropna(subset=[score_col])
            display = display.sort_values(
                score_col,
                ascending=False,
            ).head(10)

            fig = px.bar(
                display,
                x=score_col,
                y=service_col,
                orientation="h",
                title="Available service evidence ranking",
            )
            fig.update_layout(yaxis=dict(autorange="reversed"))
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
        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Evidence-driven analysis</div>
                <div class="panel-copy">
                    Deterministic telemetry processing is the evidence layer.
                    Statistical anomaly scores and service relationships are
                    investigative signals, not proof of causation.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Safe remediation philosophy</div>
                <div class="panel-copy">
                    Proposed changes require validation and human approval.
                    This dashboard does not execute production remediation.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# -----------------------------------------------------------------------------
# 7. INCIDENT INVESTIGATION
# -----------------------------------------------------------------------------
elif page == "Incident Investigation":

    page_header(
        "Incident Investigation",
        "Explore benchmark incidents and compare the available evidence "
        "for individual failure scenarios.",
    )

    results = get_data("benchmark_results")

    if results is None:
        show_missing("Benchmark incident results are unavailable.")
    else:
        case_col = find_column(
            results,
            ["case", "case_id", "incident_id"],
        )
        gt_col = find_column(
            results,
            ["ground_truth_service", "ground_truth"],
        )
        config_col = find_column(
            results,
            ["configuration", "config"],
        )
        rank_col = find_column(
            results,
            ["ground_truth_rank", "gt_rank"],
        )
        top1_col = find_column(results, ["top1"])
        top3_col = find_column(results, ["top3"])
        mrr_col = find_column(
            results,
            ["reciprocal_rank", "mrr"],
        )

        if not case_col:
            show_dataframe(results)
        else:
            cases = sorted(
                results[case_col].dropna().astype(str).unique()
            )

            selected_case = st.selectbox(
                "Select incident",
                cases,
            )

            incident = results[
                results[case_col].astype(str) == selected_case
            ].copy()

            st.markdown(f"### {selected_case}")

            if gt_col and not incident.empty:
                st.markdown(
                    f"**Ground-truth service:** "
                    f"`{incident[gt_col].iloc[0]}`"
                )

            if config_col and rank_col:
                st.markdown("#### Configuration comparison")

                cols = st.columns(min(3, len(incident)))

                for i, (_, row) in enumerate(
                    incident.head(3).iterrows()
                ):
                    with cols[i]:
                        rank_value = pd.to_numeric(
                            pd.Series([row[rank_col]]),
                            errors="coerce",
                        ).iloc[0]

                        rank_label = (
                            f"Rank {rank_value:.0f}"
                            if pd.notna(rank_value)
                            else "Not evaluated"
                        )

                        metric_card(
                            str(row[config_col]).upper(),
                            rank_label,
                            "Ground-truth service rank",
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
                    rank_col,
                ]
                if c and c in incident.columns
            ]

            show_dataframe(incident[display_cols])

            st.markdown("#### Incident interpretation")

            if rank_col:
                ranks = pd.to_numeric(
                    incident[rank_col],
                    errors="coerce",
                )

                if ranks.notna().any():
                    best = ranks.min()

                    st.write(
                        f"The best ground-truth rank among the "
                        f"available configurations is **{best:.0f}**."
                    )

                    st.caption(
                        "A rank of 1 means the ground-truth service was "
                        "ranked first. Rankings are benchmark outcomes, "
                        "not proof of causality."
                    )


# -----------------------------------------------------------------------------
# 8. TELEMETRY INTELLIGENCE
# -----------------------------------------------------------------------------
elif page == "Telemetry Intelligence":

    page_header(
        "Telemetry Intelligence",
        "Multi-source monitoring evidence across metrics, logs and traces.",
    )

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Metrics",
            "Logs",
            "Multi-Signal Ranking",
            "Coverage",
        ]
    )

    with tab1:
        section_header("METRIC ANOMALY EVIDENCE")

        metric_summary = first_existing(
            "master_metric_summary",
            "metric_ranking",
        )

        metric_events = get_data("master_metric_anomalies")

        if metric_summary is not None:
            service_col = get_service_column(metric_summary)

            show_dataframe(metric_summary, 400)

            score_col = find_column(
                metric_summary,
                [
                    "total_anomalies",
                    "anomalies",
                    "anomaly_count",
                    "max_anomaly_rate",
                    "mean_anomaly_rate",
                ],
            )

            if service_col and score_col:
                chart_data = metric_summary.copy()
                chart_data[score_col] = pd.to_numeric(
                    chart_data[score_col],
                    errors="coerce",
                )
                chart_data = chart_data.dropna(subset=[score_col])

                fig = px.bar(
                    chart_data,
                    x=service_col,
                    y=score_col,
                    title="Metric evidence by service",
                )
                dark_plot(fig)

        elif metric_events is not None:
            show_dataframe(metric_events.head(500))
        else:
            show_missing("Metric artifacts unavailable.")

    with tab2:
        section_header("LOG INTELLIGENCE")

        log_summary = get_data("master_log_temporal_summary")
        log_templates = get_data("master_log_templates")
        log_windows = get_data("master_log_windows")
        log_events = get_data("master_log_anomaly_events")

        if log_summary is not None:
            st.markdown("#### Temporal log summary")
            show_dataframe(log_summary)

        if log_windows is not None:
            st.markdown("#### Temporal log windows")
            show_dataframe(log_windows.tail(300))

        if log_events is not None:
            st.markdown("#### Log anomaly events")
            show_dataframe(log_events.tail(300))

        if log_templates is not None:
            st.markdown("#### Log template inventory")
            show_dataframe(log_templates.head(300))

        if all(
            item is None
            for item in [
                log_summary,
                log_windows,
                log_templates,
                log_events,
            ]
        ):
            show_missing("Log artifacts unavailable.")

    with tab3:
        section_header("MULTI-SIGNAL EVIDENCE FUSION")

        fusion = first_existing(
            "multi_signal_ranking",
            "fusion_evidence",
            "fusion_ranking",
        )

        if fusion is not None:
            show_dataframe(fusion)

            service_col = get_service_column(fusion)

            score_cols = [
                c
                for c in fusion.columns
                if any(
                    word in c.lower()
                    for word in [
                        "metric",
                        "log",
                        "trace",
                        "fusion",
                        "score",
                    ]
                )
                and pd.api.types.is_numeric_dtype(fusion[c])
            ]

            if service_col and score_cols:
                selected_score = st.selectbox(
                    "Evidence score to visualize",
                    score_cols,
                )

                chart = fusion.copy()
                chart[selected_score] = pd.to_numeric(
                    chart[selected_score],
                    errors="coerce",
                )
                chart = chart.dropna(subset=[selected_score])
                chart = chart.sort_values(
                    selected_score,
                    ascending=False,
                )

                fig = px.bar(
                    chart,
                    x=selected_score,
                    y=service_col,
                    orientation="h",
                    title=selected_score,
                )
                fig.update_layout(
                    yaxis=dict(autorange="reversed")
                )
                dark_plot(fig)
        else:
            show_missing("Multi-signal ranking unavailable.")

    with tab4:
        section_header("TELEMETRY SERVICE COVERAGE")

        metric_services = get_data("master_metric_summary")
        trace_services = get_data("master_trace_summary")
        log_services = get_data("master_log_temporal_summary")

        coverage_rows = []

        for name, df in [
            ("Metrics", metric_services),
            ("Logs", log_services),
            ("Traces", trace_services),
        ]:
            if df is not None:
                service_col = get_service_column(df)
                count = (
                    df[service_col].nunique()
                    if service_col
                    else len(df)
                )
                coverage_rows.append(
                    {
                        "channel": name,
                        "service_count": count,
                    }
                )

        if coverage_rows:
            coverage_df = pd.DataFrame(coverage_rows)
            show_dataframe(coverage_df)

            fig = px.bar(
                coverage_df,
                x="channel",
                y="service_count",
                title="Services represented in each telemetry channel",
            )
            dark_plot(fig)
        else:
            show_missing("Telemetry coverage artifacts unavailable.")


# -----------------------------------------------------------------------------
# 9. ROOT CAUSE ANALYSIS
# -----------------------------------------------------------------------------
elif page == "Root Cause Analysis":

    page_header(
        "Root Cause Analysis",
        "Inspect candidate rankings, service dependency evidence and "
        "temporal propagation artifacts.",
    )

    tab1, tab2, tab3 = st.tabs(
        [
            "Candidate Ranking",
            "Dependency Graph",
            "Propagation",
        ]
    )

    with tab1:
        ranking = first_existing(
            "fusion_ranking",
            "graph_ranking",
            "candidate_ranking",
            "multi_signal_ranking",
        )

        if ranking is not None:
            show_dataframe(ranking)

            service_col = get_service_column(ranking)
            score_col = get_score_column(ranking)

            if service_col and score_col:
                chart = ranking.copy()
                chart[score_col] = pd.to_numeric(
                    chart[score_col],
                    errors="coerce",
                )
                chart = chart.dropna(subset=[score_col])
                chart = chart.sort_values(
                    score_col,
                    ascending=False,
                )

                fig = px.bar(
                    chart,
                    x=score_col,
                    y=service_col,
                    orientation="h",
                    title="Root-cause candidate ranking",
                )
                fig.update_layout(
                    yaxis=dict(autorange="reversed")
                )
                dark_plot(fig)

            st.warning(
                "Candidate rankings represent evidence-based hypotheses. "
                "They do not establish causal root cause."
            )
        else:
            show_missing("Root-cause ranking artifacts unavailable.")

    with tab2:
        dependencies = first_existing(
            "dependency_edges",
            "master_trace_dependencies",
        )

        if dependencies is not None:
            make_dependency_graph(dependencies)
            st.markdown("#### Dependency evidence records")
            show_dataframe(dependencies)
        else:
            show_missing("Dependency artifacts unavailable.")

    with tab3:
        propagation = get_data("service_graph_features")

        if propagation is not None:
            show_dataframe(propagation)
        else:
            show_missing(
                "No separate temporal propagation ranking is registered. "
                "Inspect the available graph and trace evidence instead."
            )


# -----------------------------------------------------------------------------
# 10. TRACE FORENSICS
# -----------------------------------------------------------------------------
elif page == "Trace Forensics":

    page_header(
        "Trace Forensics",
        "Operation-normalized latency, trace anomalies, temporal clustering "
        "and parent-child evidence.",
    )

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Trace Overview",
            "Operation Analysis",
            "Temporal Analysis",
            "Parent-Child Evidence",
        ]
    )

    with tab1:
        summary = get_data("master_trace_summary")
        anomalies = get_data("master_trace_anomalies")

        if summary is not None:
            show_dataframe(summary)

            service_col = get_service_column(summary)
            anomaly_col = find_column(
                summary,
                [
                    "duration_anomalies",
                    "anomalies",
                    "trace_anomaly_rate",
                    "anomaly_count",
                ],
            )

            if service_col and anomaly_col:
                chart = summary.copy()
                chart[anomaly_col] = pd.to_numeric(
                    chart[anomaly_col],
                    errors="coerce",
                )
                chart = chart.dropna(subset=[anomaly_col])

                fig = px.bar(
                    chart,
                    x=service_col,
                    y=anomaly_col,
                    title="Trace anomaly evidence by service",
                )
                dark_plot(fig)

        if anomalies is not None:
            st.markdown("#### Trace anomaly records")
            show_dataframe(anomalies.head(500))

        if summary is None and anomalies is None:
            show_missing("Trace artifacts unavailable.")

    with tab2:
        operation_ranking = get_data("operation_trace_ranking")
        operation_audit = get_data("operation_trace_audit")

        if operation_ranking is not None:
            st.markdown(
                "#### Operation-normalized service ranking"
            )
            show_dataframe(operation_ranking)

        if operation_audit is not None:
            st.markdown("#### Operation-level audit")

            severity_col = find_column(
                operation_audit,
                ["tail_severity"],
            )

            if severity_col:
                audit_display = operation_audit.sort_values(
                    severity_col,
                    ascending=False,
                ).head(500)
            else:
                audit_display = operation_audit.head(500)

            show_dataframe(audit_display)

        if operation_ranking is None and operation_audit is None:
            show_missing("Step 54.8 artifacts unavailable.")

        st.caption(
            "The 99th-percentile threshold used in Step 54.8 produces "
            "approximately 1% exceedances by construction. Its score "
            "should not be interpreted as validated RCA confidence."
        )

    with tab3:
        temporal_summary = get_data("temporal_trace_summary")
        temporal_windows = get_data("temporal_trace_windows")

        if temporal_summary is not None:
            st.markdown("#### Service temporal summary")
            show_dataframe(temporal_summary)

        if temporal_windows is not None:
            st.markdown("#### Temporal windows")

            service_col = get_service_column(temporal_windows)

            if service_col:
                services = sorted(
                    temporal_windows[service_col]
                    .dropna()
                    .astype(str)
                    .unique()
                )

                selected_service = st.selectbox(
                    "Filter service",
                    ["All services"] + services,
                )

                if selected_service != "All services":
                    temporal_windows = temporal_windows[
                        temporal_windows[service_col].astype(str)
                        == selected_service
                    ]

            show_dataframe(temporal_windows.tail(500))

        if temporal_summary is None and temporal_windows is None:
            show_missing("Step 54.9 temporal artifacts unavailable.")

    with tab4:
        parent_child = get_data("parent_child_evidence")

        if parent_child is not None:
            show_dataframe(parent_child)

            parent_col = find_column(
                parent_child,
                ["parent_service"],
            )
            child_col = find_column(
                parent_child,
                ["child_service", "serviceName"],
            )
            joint_col = find_column(
                parent_child,
                ["both_anomalous_rate"],
            )
            parent_rate_col = find_column(
                parent_child,
                ["parent_anomaly_rate"],
            )
            child_rate_col = find_column(
                parent_child,
                ["child_anomaly_rate"],
            )
            calls_col = find_column(
                parent_child,
                ["observed_calls"],
            )

            if (
                parent_col
                and child_col
                and joint_col
                and parent_rate_col
                and child_rate_col
            ):
                plot_data = parent_child.copy()

                if calls_col:
                    plot_data[calls_col] = pd.to_numeric(
                        plot_data[calls_col],
                        errors="coerce",
                    )

                fig = px.scatter(
                    plot_data,
                    x=parent_rate_col,
                    y=child_rate_col,
                    size=calls_col if calls_col else None,
                    color=joint_col,
                    hover_name=parent_col,
                    hover_data=[child_col],
                    title="Parent-child anomaly relationship",
                )
                dark_plot(fig)

            st.warning(
                "Parent-child co-occurrence is association evidence, "
                "not proof that one service caused the other's anomaly."
            )
        else:
            show_missing(
                "Step 54.9 parent-child artifact unavailable."
            )


# -----------------------------------------------------------------------------
# 11. BENCHMARK AND RESEARCH
# -----------------------------------------------------------------------------
elif page == "Benchmark & Research":

    page_header(
        "Benchmark & Research",
        "Multi-incident RCA evaluation, configuration comparisons "
        "and experimental limitations.",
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
            ["top1_accuracy", "top1"],
        )
        top3_col = find_column(
            summary,
            ["top3_accuracy", "top3"],
        )
        config_col = find_column(
            summary,
            ["configuration", "config"],
        )

        if metric_col and top3_col and config_col:
            plot_data = summary.melt(
                id_vars=[config_col],
                value_vars=[metric_col, top3_col],
                var_name="metric",
                value_name="score",
            )

            plot_data["score"] = pd.to_numeric(
                plot_data["score"],
                errors="coerce",
            )

            fig = px.bar(
                plot_data,
                x=config_col,
                y="score",
                color="metric",
                barmode="group",
                title="Top-1 and Top-3 benchmark performance",
            )
            fig.update_yaxes(tickformat=".0%")
            dark_plot(fig)
    else:
        show_missing("Benchmark summary unavailable.")

    if results is not None:
        st.markdown("### Per-incident benchmark results")

        config_col = find_column(
            results,
            ["configuration", "config"],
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
            )

            if selected_config != "All":
                results_display = results[
                    results[config_col].astype(str)
                    == selected_config
                ]
            else:
                results_display = results

            show_dataframe(results_display, 500)
        else:
            show_dataframe(results, 500)

    if coverage is not None:
        st.markdown("### Evaluation coverage")
        show_dataframe(coverage)

    if failures is not None:
        st.markdown("### Processing failures")
        show_dataframe(failures)

    st.markdown("---")
    st.markdown("### Research questions")

    st.markdown(
        """
        **RQ1 — Multi-source telemetry**

        Does combining metrics, logs and traces improve root-cause
        localization compared with metrics-only analysis?

        **RQ2 — Dependency-aware localization**

        Does service dependency evidence improve candidate ranking
        beyond correlation-based approaches?

        **RQ3 — Evidence-grounded investigation**

        Can retrieval-grounded agent orchestration reduce unsupported
        recommendations while maintaining investigation quality?
        """
    )

    st.markdown("### Current benchmark findings")

    st.warning(
        """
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
        """
    )

    st.markdown("### Experimental limitations")

    st.markdown(
        """
        - Incidents share only five ground-truth service labels.
        - Fault scenarios must be grouped appropriately during splitting.
        - Service-name mismatches require explicit identity validation.
        - Correlation and dependency relationships do not prove causality.
        - Anomaly scores are not calibrated probabilities.
        - The 90-incident experiment must be evaluated on an untouched
          grouped test set before making generalization claims.
        """
    )


# -----------------------------------------------------------------------------
# 12. SYSTEM ARCHITECTURE
# -----------------------------------------------------------------------------
elif page == "System Architecture":

    page_header(
        "System Architecture",
        "Evidence-first architecture for autonomous reliability investigation.",
    )

    architecture = [
        (
            "01",
            "TELEMETRY INGESTION",
            "Metrics • Logs • Distributed Traces",
            "IMPLEMENTED",
        ),
        (
            "02",
            "DATA VALIDATION",
            "Schema checks • Timestamp normalization • Service identity",
            "PARTIALLY IMPLEMENTED",
        ),
        (
            "03",
            "ANOMALY DETECTION",
            "Robust statistics • Operation-level analysis • Temporal patterns",
            "RESEARCH ARTIFACTS",
        ),
        (
            "04",
            "EVIDENCE FUSION",
            "Cross-channel evidence • Service ranking • Dependency graph",
            "EXPERIMENTAL",
        ),
        (
            "05",
            "ROOT CAUSE INVESTIGATION",
            "Candidate ranking • Evidence explanation • Confidence assessment",
            "EXPERIMENTAL",
        ),
        (
            "06",
            "RETRIEVAL & AGENT ORCHESTRATION",
            "Technical documentation • Runbooks • Typed agent workflows",
            "PLANNED",
        ),
        (
            "07",
            "REMEDIATION PROPOSAL",
            "Suggested changes • Risk assessment • Approval requirement",
            "PLANNED",
        ),
        (
            "08",
            "VALIDATION & AUDIT",
            "Sandbox tests • Regression checks • Human approval • Audit trail",
            "PLANNED",
        ),
    ]

    for number, title, description, status in architecture:
        status_color = (
            "#55d6a4"
            if status == "IMPLEMENTED"
            else "#f4c16b"
            if status in ["PARTIALLY IMPLEMENTED", "EXPERIMENTAL"]
            else "#ae91ff"
        )

        st.markdown(
            f"""
            <div class="panel" style="
                display:flex;
                gap:18px;
                align-items:center;
                flex-wrap:wrap;">
                <div style="
                    font-family:'DM Mono';
                    font-size:23px;
                    color:#56d8e8;
                    min-width:35px;">
                    {number}
                </div>
                <div style="flex:1;min-width:220px;">
                    <div class="panel-title">{title}</div>
                    <div class="small-muted">{description}</div>
                </div>
                <div style="
                    color:{status_color};
                    font-family:'DM Mono';
                    font-size:9px;
                    letter-spacing:1px;
                    border:1px solid {status_color};
                    padding:5px 9px;
                    border-radius:20px;">
                    {status}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### Design principles")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Deterministic evidence</div>
                <div class="panel-copy">
                    - Statistical detectors produce measurable signals.<br>
                    - Typed schemas constrain data exchange.<br>
                    - Benchmark metrics assess ranking performance.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Controlled autonomy</div>
                <div class="panel-copy">
                    - Agents investigate and propose.<br>
                    - Remediation is validated in isolation.<br>
                    - Production actions require human approval.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.info(
        "This dashboard visualizes available research artifacts. "
        "It does not imply that every planned agent, API, RAG or "
        "sandbox component is already implemented."
    )


# -----------------------------------------------------------------------------
# 13. ARTIFACT REGISTRY
# -----------------------------------------------------------------------------
elif page == "Artifact Registry":

    page_header(
        "Artifact Registry",
        "Inspect the research outputs available to FAULTLINE AI.",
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
            "Expected artifact names",
        )

    with c2:
        metric_card(
            "AVAILABLE",
            str(present),
            "Files detected",
        )

    with c3:
        metric_card(
            "MISSING",
            str(missing),
            "Not found in data directory",
        )

    section_header("AVAILABLE ARTIFACTS")

    if not registry.empty:
        show_dataframe(registry, 500)
    else:
        st.info(
            "No registered artifacts were found in the selected data directory."
        )

    section_header("MISSING ARTIFACTS")

    available_names = (
        set(registry["filename"])
        if not registry.empty
        else set()
    )

    missing_rows = [
        {
            "artifact": key,
            "expected_filename": filename,
        }
        for key, filename in ARTIFACTS.items()
        if filename not in available_names
    ]

    if missing_rows:
        show_dataframe(
            pd.DataFrame(missing_rows),
            400,
        )
    else:
        st.success(
            "All registered artifact files are available."
        )

    st.markdown("### Data management")

    st.write(
        "The application reads CSV artifacts from the processed "
        "directory. It does not modify or overwrite your research outputs."
    )

    if st.button("Refresh artifact cache"):
        load_artifact.clear()
        st.success(
            "Artifact cache cleared. Reload the page to refresh data."
        )


# -----------------------------------------------------------------------------
# 14. FOOTER
# -----------------------------------------------------------------------------
st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        padding:20px 0 10px 0;
        color:#8292a9;
        font-size:11px;
        letter-spacing:1px;">
        <span style="color:#56d8e8;">FAULTLINE AI</span>
        &nbsp; | &nbsp;
        AUTONOMOUS SOFTWARE RELIABILITY ENGINEERING
        <br><br>
        Research prototype • Evidence-grounded analysis •
        Human-controlled remediation
    </div>
    """,
    unsafe_allow_html=True,
)




