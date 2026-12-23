# ============================================================================
# FAULTLINE AI
# Autonomous Software Reliability Engineering & Root Cause Investigation
# Research Dashboard | FRONTIER//26
# ============================================================================

import os
import glob
import json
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
# 2. THEME AND CUSTOM CSS
# ============================================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #080b12;
    --surface: #101725;
    --surface2: #141e30;
    --border: #25334a;
    --text: #e8edf7;
    --muted: #8492a8;
    --cyan: #56d8e8;
    --blue: #638bff;
    --purple: #a78bfa;
    --red: #ff647c;
    --green: #4adea2;
    --amber: #f5bd61;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(53, 99, 190, 0.12), transparent 35%),
        radial-gradient(ellipse at 90% 5%, rgba(133, 87, 200, 0.10), transparent 30%),
        var(--bg);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(8, 11, 18, 0.85);
}

[data-testid="stSidebar"] {
    background: #0b111d;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--text);
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text) !important;
}

p, label, span {
    color: var(--text);
}

.hero {
    padding: 32px 34px;
    border: 1px solid #2b405c;
    border-radius: 20px;
    background:
        linear-gradient(120deg, rgba(25, 49, 79, 0.92), rgba(20, 25, 46, 0.95)),
        #101725;
    margin-bottom: 25px;
    position: relative;
    overflow: hidden;
}

.hero-kicker {
    font-family: 'DM Mono', monospace;
    color: var(--cyan);
    font-size: 11px;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(32px, 5vw, 52px);
    font-weight: 700;
    letter-spacing: -2px;
    line-height: 1.1;
    color: #f5f8ff;
}

.hero-description {
    color: #aab8ce;
    max-width: 760px;
    line-height: 1.7;
    font-size: 14px;
    margin-top: 12px;
}

.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 2px;
    color: var(--cyan);
    margin: 25px 0 12px 0;
    text-transform: uppercase;
}

.metric-card {
    background: linear-gradient(145deg, #121d2e, #0e1623);
    border: 1px solid #263750;
    border-radius: 15px;
    padding: 19px 20px;
    min-height: 112px;
}

.metric-label {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 1.5px;
    color: #8fa1ba;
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
    color: #7e91aa;
    margin-top: 4px;
}

.panel {
    background: #101725;
    border: 1px solid #25334a;
    border-radius: 15px;
    padding: 19px;
    margin-bottom: 15px;
}

.panel-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 17px;
    font-weight: 600;
    margin-bottom: 5px;
}

.panel-subtitle {
    font-size: 11px;
    color: #8595aa;
    margin-bottom: 14px;
}

.status-chip {
    display: inline-block;
    padding: 5px 10px;
    border: 1px solid #275c54;
    background: rgba(74, 222, 162, 0.08);
    border-radius: 30px;
    color: #4adea2;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 1px;
}

.small-muted {
    color: #8595aa;
    font-size: 12px;
}

div[data-testid="stMetric"] {
    background: #101725;
    border: 1px solid #263750;
    border-radius: 14px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #93a5bd;
}

div[data-testid="stMetricValue"] {
    color: #edf4ff;
}

.stButton > button {
    border: 1px solid #36547b;
    background: linear-gradient(100deg, #244e83, #394c92);
    color: white;
    border-radius: 9px;
}

.stButton > button:hover {
    border-color: var(--cyan);
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #263750;
    border-radius: 12px;
}

hr {
    border-color: #25334a;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ============================================================================
# 3. DATA DIRECTORY AND ARTIFACT REGISTRY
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

    "master_trace_anomalies": "master_trace_anomalies.csv",
    "master_trace_summary": "master_trace_summary.csv",
    "master_trace_dependencies": "master_trace_dependencies.csv",

    "multi_signal_ranking": "master_multi_signal_ranking.csv",

    "metric_calibrated": "step53_calibrated_metric_events.csv",
    "metric_ranking": "step53_metric_service_ranking.csv",
    "trace_calibrated": "step53_calibrated_trace_events.csv",
    "trace_ranking": "step53_trace_service_ranking.csv",

    "dependency_audit": "step52_trace_dependency_audit.csv",
    "trace_audit": "step52_trace_anomaly_audit.csv",
    "trace_summary": "step52_trace_summary.csv",

    "operation_trace_audit": "step54_8_operation_trace_audit.csv",
    "operation_trace_ranking": "step54_8_operation_normalized_trace_ranking.csv",

    "temporal_trace_windows": "step54_9_trace_temporal_windows.csv",
    "temporal_trace_summary": "step54_9_trace_temporal_summary.csv",
    "parent_child_evidence": "step54_9_parent_child_evidence.csv",
    "operation_deviation_spans": "step54_9_operation_deviation_spans.csv",

    "fusion_ranking": "three_channel_root_cause_ranking.csv",
    "fusion_evidence": "three_channel_evidence_fusion.csv",
    "graph_ranking": "graph_enhanced_root_cause_ranking.csv",
    "propagation_ranking": "temporal_propagation_ranking.csv",
    "incident_report": "incident_report.json",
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


def available_artifacts():

    available = []

    for key, filename in ARTIFACTS.items():
        if (DATA_DIR / filename).exists():
            available.append({
                "artifact": key,
                "filename": filename,
                "size_kb": round(
                    (DATA_DIR / filename).stat().st_size / 1024, 2
                )
            })

    return pd.DataFrame(available)


def first_existing(*keys):

    for key in keys:
        data = get_data(key)
        if data is not None and not data.empty:
            return data

    return None


def find_column(df, possibilities):

    if df is None:
        return None

    lookup = {c.lower(): c for c in df.columns}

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
        message + " Run the corresponding research pipeline step "
        "and place its CSV output in the processed directory."
    )


def show_dataframe(df, height=350):

    if df is None or df.empty:
        st.info("No data available for this section.")
        return

    st.dataframe(
        df,
        use_container_width=True,
        height=height,
        hide_index=True
    )


def dark_plot(fig, height=380):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#cbd5e1",
            size=11
        ),
        margin=dict(l=15, r=15, t=45, b=15),
        height=height,
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    st.plotly_chart(fig, use_container_width=True)


# ============================================================================
# 4. SIDEBAR NAVIGATION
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
            color: #8292a9;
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
# 5. COMMAND CENTER
# ============================================================================

if page == "Command Center":

    st.markdown("""
    <div class="hero">
        <div class="hero-kicker">AUTONOMOUS SOFTWARE RELIABILITY ENGINEERING</div>
        <div class="hero-title">Understand failures.<br>Trace the evidence.</div>
        <div class="hero-description">
            FAULTLINE AI is a research-oriented incident investigation
            platform that combines telemetry analysis, anomaly detection,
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
        "Metrics reflect the locally available research artifacts."
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        if benchmark is not None:
            cases = benchmark[
                benchmark["configuration"] == "all_channels"
            ]["case"].nunique()
            metric_card("BENCHMARK INCIDENTS", format_number(cases),
                        "All-channel configuration")
        else:
            metric_card("BENCHMARK INCIDENTS", "—", "Artifact unavailable")

    with c2:
        metric_card(
            "METRIC ANOMALIES",
            format_number(len(metric)) if metric is not None else "—",
            "Available metric events"
        )

    with c3:
        metric_card(
            "TRACE ANOMALIES",
            format_number(len(trace)) if trace is not None else "—",
            "Available trace events"
        )

    with c4:
        metric_card(
            "LOG TEMPLATES",
            format_number(len(templates)) if templates is not None else "—",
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
                display[score_col], errors="coerce"
            )

            display = display.dropna(subset=[score_col])
            display = display.sort_values(score_col, ascending=False).head(10)

            fig = px.bar(
                display,
                x=score_col,
                y=service_col,
                orientation="h",
                title="Available service evidence ranking"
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
        st.markdown("""
        <div class="panel">
            <div class="panel-title">Evidence-driven analysis</div>
            <p class="small-muted">
                Deterministic telemetry processing is the evidence layer.
                Statistical anomaly scores and service relationships are
                treated as investigative signals, not proof of causation.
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
# 6. INCIDENT INVESTIGATION
# ============================================================================

elif page == "Incident Investigation":

    st.title("Incident Investigation")
    st.caption(
        "Explore benchmark incidents and the available evidence for "
        "individual failure scenarios."
    )

    results = get_data("benchmark_results")

    if results is None:
        show_missing("Benchmark incident results are unavailable.")
    else:

        case_col = find_column(results, ["case", "case_id"])
        gt_col = find_column(
            results, ["ground_truth_service", "ground_truth"]
        )
        config_col = find_column(
            results, ["configuration", "config"]
        )
        rank_col = find_column(
            results, ["ground_truth_rank", "gt_rank"]
        )
        top1_col = find_column(results, ["top1"])
        top3_col = find_column(results, ["top3"])
        mrr_col = find_column(
            results, ["reciprocal_rank", "mrr"]
        )

        if not case_col:
            show_dataframe(results)
        else:

            cases = sorted(results[case_col].dropna().astype(str).unique())

            selected_case = st.selectbox(
                "Select incident",
                cases
            )

            incident = results[
                results[case_col].astype(str) == selected_case
            ].copy()

            st.markdown(f"### {selected_case}")

            if gt_col:
                st.markdown(
                    f"**Ground-truth service:** `{incident[gt_col].iloc[0]}`"
                )

            if config_col:
                st.markdown("#### Configuration comparison")

            cols = st.columns(3)

            for i, col in enumerate(cols):
                if config_col and rank_col:
                    row = incident.iloc[
                        min(i, len(incident) - 1)
                    ]

                    with col:
                        metric_card(
                            str(row[config_col]).upper(),
                            f"Rank {safe_number(row[rank_col]):.0f}",
                            "Ground-truth service rank"
                        )

            display_cols = [
                c for c in [
                    case_col, gt_col, config_col,
                    "metric_services", "log_services",
                    "trace_services", "candidate_services",
                    "evaluated", top1_col, top3_col,
                    mrr_col, rank_col
                ] if c and c in incident.columns
            ]

            show_dataframe(incident[display_cols])

            st.markdown("#### Incident interpretation")

            if rank_col:
                ranks = pd.to_numeric(
                    incident[rank_col], errors="coerce"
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


# ============================================================================
# 7. TELEMETRY INTELLIGENCE
# ============================================================================

elif page == "Telemetry Intelligence":

    st.title("Telemetry Intelligence")
    st.caption(
        "Multi-source monitoring evidence across metrics, logs and traces."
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

        metric_events = first_existing(
            "master_metric_anomalies",
            "metric_calibrated"
        )

        if metric_summary is not None:

            service_col = find_column(
                metric_summary, ["service", "serviceName"]
            )

            if service_col:
                show_dataframe(metric_summary, 400)

                numeric = metric_summary.select_dtypes(
                    include=np.number
                )

                if not numeric.empty:
                    chart_data = metric_summary.copy()
                    chart_data["service"] = chart_data[service_col]

                    score_col = find_column(
                        chart_data,
                        [
                            "total_anomalies",
                            "anomalies",
                            "anomaly_count",
                            "max_anomaly_rate"
                        ]
                    )

                    if score_col:
                        fig = px.bar(
                            chart_data,
                            x="service",
                            y=score_col,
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

        log_windows = get_data("master_log_windows")
        log_templates = get_data("master_log_templates")

        if log_summary is not None:
            show_dataframe(log_summary)

        if log_windows is not None:
            st.markdown("#### Temporal log windows")
            show_dataframe(log_windows.tail(300))

        if log_templates is not None:
            st.markdown("#### Log template inventory")
            show_dataframe(log_templates.head(300))

        if all(
            x is None
            for x in [log_summary, log_windows, log_templates]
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
                fusion, ["service", "serviceName"]
            )

            if service_col:
                score_cols = [
                    c for c in fusion.columns
                    if any(
                        word in c.lower()
                        for word in [
                            "metric", "log", "trace", "fusion", "score"
                        ]
                    )
                    and pd.api.types.is_numeric_dtype(fusion[c])
                ]

                if score_cols:
                    selected_score = st.selectbox(
                        "Evidence score to visualize",
                        score_cols
                    )

                    chart = fusion.copy()
                    chart[selected_score] = pd.to_numeric(
                        chart[selected_score], errors="coerce"
                    )

                    chart = chart.dropna(subset=[selected_score])

                    fig = px.bar(
                        chart.sort_values(
                            selected_score, ascending=False
                        ),
                        x=selected_score,
                        y=service_col,
                        orientation="h",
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

        metric_services = get_data("master_metric_summary")
        trace_services = get_data("master_trace_summary")
        log_services = get_data("master_log_temporal_summary")

        coverage_rows = []

        for name, df in [
            ("Metrics", metric_services),
            ("Logs", log_services),
            ("Traces", trace_services)
        ]:

            if df is not None:

                col = find_column(
                    df, ["service", "serviceName"]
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
            coverage_df = pd.DataFrame(coverage_rows)
            show_dataframe(coverage_df)

            fig = px.bar(
                coverage_df,
                x="channel",
                y="service_count",
                title="Services represented in each telemetry channel"
            )
            dark_plot(fig)

        else:
            show_missing("Telemetry coverage artifacts unavailable.")


# ============================================================================
# 8. ROOT CAUSE ANALYSIS
# ============================================================================

elif page == "Root Cause Analysis":

    st.title("Root Cause Analysis")
    st.caption(
        "Inspect service rankings, dependency evidence and temporal "
        "propagation artifacts."
    )

    tab1, tab2, tab3 = st.tabs([
        "Candidate Ranking",
        "Dependency Graph",
        "Propagation"
    ])

    with tab1:

        ranking = first_existing(
            "fusion_ranking",
            "graph_ranking",
            "propagation_ranking",
            "multi_signal_ranking"
        )

        if ranking is not None:
            show_dataframe(ranking)

            service_col = find_column(
                ranking, ["service", "serviceName"]
            )
            score_col = find_column(
                ranking,
                [
                    "score", "fusion_score", "combined_score",
                    "rank_score", "final_score"
                ]
            )

            if service_col and score_col:
                fig = px.bar(
                    ranking,
                    x=score_col,
                    y=service_col,
                    orientation="h",
                    title="Root-cause candidate ranking"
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
            "master_trace_dependencies",
            "dependency_audit"
        )

        if dependencies is not None:

            show_dataframe(dependencies)

            parent_col = find_column(
                dependencies,
                ["parent_service", "source", "parent"]
            )
            child_col = find_column(
                dependencies,
                ["serviceName", "child_service", "target"]
            )
            count_col = find_column(
                dependencies,
                ["observed_calls", "calls", "count"]
            )

            if parent_col and child_col:

                if count_col:
                    fig = px.bar(
                        dependencies.sort_values(
                            count_col, ascending=False
                        ),
                        x=count_col,
                        y=parent_col,
                        color=child_col,
                        orientation="h",
                        title="Observed service dependency calls"
                    )
                    dark_plot(fig)
                else:
                    st.write(
                        "Parent-child relationships are available "
                        "in the table above."
                    )

        else:
            show_missing("Dependency artifacts unavailable.")

    with tab3:

        propagation = get_data("propagation_ranking")

        if propagation is not None:
            show_dataframe(propagation)
        else:
            show_missing("Temporal propagation ranking unavailable.")


# ============================================================================
# 9. TRACE FORENSICS
# ============================================================================

elif page == "Trace Forensics":

    st.title("Trace Forensics")
    st.caption(
        "Operation-normalized latency, trace anomalies, temporal clustering "
        "and parent-child evidence."
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Trace Overview",
        "Operation Analysis",
        "Temporal Analysis",
        "Parent-Child Evidence"
    ])

    with tab1:

        summary = first_existing(
            "master_trace_summary",
            "trace_summary"
        )

        anomalies = first_existing(
            "master_trace_anomalies",
            "trace_calibrated"
        )

        if summary is not None:

            show_dataframe(summary)

            service_col = find_column(
                summary, ["serviceName", "service"]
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
                    title="Trace anomaly evidence by service"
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
            st.markdown("#### Operation-normalized service ranking")
            show_dataframe(operation_ranking)

        if operation_audit is not None:
            st.markdown("#### Operation-level audit")
            show_dataframe(
                operation_audit.sort_values(
                    "tail_severity",
                    ascending=False
                ).head(500)
                if "tail_severity" in operation_audit.columns
                else operation_audit.head(500)
            )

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

            service_col = find_column(
                temporal_windows, ["serviceName", "service"]
            )

            if service_col:
                services = sorted(
                    temporal_windows[service_col]
                    .dropna().astype(str).unique()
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

            show_dataframe(temporal_windows.tail(500))

        if temporal_summary is None and temporal_windows is None:
            show_missing("Step 54.9 temporal artifacts unavailable.")

    with tab4:

        parent_child = get_data("parent_child_evidence")

        if parent_child is not None:

            show_dataframe(parent_child)

            parent_col = find_column(
                parent_child, ["parent_service"]
            )
            child_col = find_column(
                parent_child, ["serviceName"]
            )
            joint_col = find_column(
                parent_child, ["both_anomalous_rate"]
            )

            if parent_col and child_col and joint_col:

                fig = px.scatter(
                    parent_child,
                    x="parent_anomaly_rate",
                    y="child_anomaly_rate",
                    size="observed_calls",
                    color="both_anomalous_rate",
                    hover_name=parent_col,
                    hover_data=[child_col],
                    title="Parent-child anomaly relationship"
                )
                dark_plot(fig)

            st.warning(
                "Parent-child co-occurrence is association evidence, "
                "not proof that one service caused the other's anomaly."
            )

        else:
            show_missing("Step 54.9 parent-child artifact unavailable.")


# ============================================================================
# 10. BENCHMARK AND RESEARCH
# ============================================================================

elif page == "Benchmark & Research":

    st.title("Benchmark & Research")
    st.caption(
        "Multi-incident RCA evaluation, configuration comparisons "
        "and experimental limitations."
    )

    summary = get_data("benchmark_summary")
    results = get_data("benchmark_results")
    coverage = get_data("benchmark_coverage")
    failures = get_data("processing_failures")

    if summary is not None:

        st.markdown("### Benchmark configuration results")
        show_dataframe(summary)

        metric_col = find_column(
            summary, ["top1_accuracy", "top1"]
        )
        top3_col = find_column(
            summary, ["top3_accuracy", "top3"]
        )
        config_col = find_column(
            summary, ["configuration", "config"]
        )

        if metric_col and top3_col and config_col:

            plot_data = summary.melt(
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
                title="Top-1 and Top-3 benchmark performance"
            )
            fig.update_yaxes(tickformat=".0%")
            dark_plot(fig)

    else:
        show_missing("Benchmark summary unavailable.")

    if results is not None:

        st.markdown("### Per-incident benchmark results")

        if "configuration" in results.columns:

            configs = sorted(
                results["configuration"]
                .dropna().astype(str).unique()
            )

            selected_config = st.selectbox(
                "Benchmark configuration",
                ["All"] + configs
            )

            if selected_config != "All":
                results = results[
                    results["configuration"].astype(str)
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
# 11. SYSTEM ARCHITECTURE
# ============================================================================

elif page == "System Architecture":

    st.title("System Architecture")
    st.caption(
        "Evidence-first architecture for autonomous reliability investigation."
    )

    architecture = [
        ("01", "TELEMETRY INGESTION",
         "Metrics • Logs • Distributed Traces"),
        ("02", "DATA VALIDATION",
         "Schema checks • Timestamp normalization • Service identity"),
        ("03", "ANOMALY DETECTION",
         "Robust statistics • Operation-level analysis • Temporal patterns"),
        ("04", "EVIDENCE FUSION",
         "Cross-channel evidence • Service ranking • Dependency graph"),
        ("05", "ROOT CAUSE INVESTIGATION",
         "Candidate ranking • Evidence explanation • Confidence assessment"),
        ("06", "RETRIEVAL & AGENT ORCHESTRATION",
         "Technical documentation • Runbooks • Typed agent workflows"),
        ("07", "REMEDIATION PROPOSAL",
         "Suggested changes • Risk assessment • Approval requirement"),
        ("08", "VALIDATION & AUDIT",
         "Sandbox tests • Regression checks • Human approval • Audit trail")
    ]

    for number, title, description in architecture:

        st.markdown(f"""
        <div class="panel" style="display:flex; gap:18px; align-items:center;">
            <div style="
                font-family:'DM Mono';
                font-size:23px;
                color:#56d8e8;
                min-width:35px;">
                {number}
            </div>
            <div>
                <div class="panel-title">{title}</div>
                <div class="small-muted">{description}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Design principles")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **Deterministic evidence**

        - Statistical detectors produce measurable signals.
        - Typed schemas constrain data exchange.
        - Benchmark metrics assess ranking performance.
        """)

    with col2:
        st.markdown("""
        **Controlled autonomy**

        - Agents investigate and propose.
        - Remediation is validated in isolation.
        - Production actions require human approval.
        """)

    st.info(
        "This dashboard visualizes available research artifacts. "
        "It does not imply that every planned agent, API, RAG or "
        "sandbox component is already implemented."
    )


# ============================================================================
# 12. ARTIFACT REGISTRY
# ============================================================================

elif page == "Artifact Registry":

    st.title("Artifact Registry")
    st.caption(
        "Inspect the local research outputs available to FAULTLINE AI."
    )

    registry = available_artifacts()

    total = len(ARTIFACTS)
    present = len(registry)
    missing = total - present

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card("REGISTERED", str(total), "Expected artifact names")

    with c2:
        metric_card("AVAILABLE", str(present), "Files detected")

    with c3:
        metric_card("MISSING", str(missing), "Not found in data directory")

    section_header("AVAILABLE ARTIFACTS")

    if not registry.empty:
        show_dataframe(registry, 500)

    section_header("MISSING ARTIFACTS")

    available_names = set(registry["filename"]) if not registry.empty else set()

    missing_rows = [
        {
            "artifact": key,
            "expected_filename": filename
        }
        for key, filename in ARTIFACTS.items()
        if filename not in available_names
    ]

    if missing_rows:
        show_dataframe(pd.DataFrame(missing_rows), 400)
    else:
        st.success("All registered artifact files are available.")

    st.markdown("### Data management")

    st.write(
        "The application reads CSV artifacts from the processed "
        "directory. It does not modify or overwrite your research outputs."
    )

    if st.button("Refresh artifact cache"):
        load_artifact.clear()
        st.success("Artifact cache cleared. Reload the page to refresh data.")


# ============================================================================
# 13. FOOTER
# ============================================================================

st.markdown("---")

st.markdown("""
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
    Research prototype • Evidence-grounded analysis • Human-controlled remediation
</div>
""", unsafe_allow_html=True)

