# FAULTLINE AI
### Autonomous Software Reliability Engineering & Root Cause Investigation

<p align="center">
  <strong>Understand failures. Trace the evidence.</strong>
</p>

<p align="center">
  <a href="https://faultline-ai-lq6l8dgoqnseig5q5wzdmb.streamlit.app/">Live Demo</a> •
  <a href="https://github.com/meenalsingh5925-creator/FAULTLINE-AI">GitHub Repository</a>
</p>

---

## Overview

FAULTLINE AI is a research-oriented software reliability intelligence platform designed to investigate failures in complex distributed systems.

It combines metrics, logs, distributed traces, anomaly analysis, service relationships and benchmark-driven root-cause ranking to help engineers examine suspicious services and prioritise potential failure sources.

The platform focuses on evidence-based investigation, transparent experimentation and interpretable analytical results rather than treating automated rankings as definitive causal conclusions.

## Inspiration

Distributed applications consist of interconnected services that continuously generate telemetry data. When failures occur, identifying the actual source can be difficult because relevant evidence is scattered across multiple services and observability channels.

FAULTLINE AI explores how telemetry intelligence and evidence-driven investigation can make software failure analysis more structured and explainable.

## Key Features

- **Command Center:** Overview of system reliability and available research artifacts.
- **Telemetry Intelligence:** Exploration of metrics, logs and distributed traces.
- **Anomaly Detection:** Identification of unusual service and operation behaviour.
- **Incident Investigation:** Evidence-based examination of potential failure sources.
- **Root Cause Analysis:** Candidate service ranking for investigation prioritisation.
- **Trace Forensics:** Analysis of distributed operations and parent-child relationships.
- **Benchmark & Research:** Evaluation of root-cause localisation across different telemetry configurations.
- **Artifact Registry:** Organisation and inspection of processed research datasets.

## Research & Benchmark Evaluation

FAULTLINE AI uses the RE2-OB benchmark to investigate root-cause localisation across 90 incidents.

### Experimental Results

| Telemetry Configuration | Top-1 Accuracy | Top-3 Accuracy | MRR |
|---|---:|---:|---:|
| Metrics Only | 14.44% | 50.00% | 0.395 |
| Metrics + Logs | 13.33% | 37.78% | 0.345 |
| All Channels | 3.33% | 26.67% | 0.252 |

**Research observation:** In the current exploratory evaluation, metrics-only analysis outperformed the multi-channel configurations. This highlights that adding telemetry sources does not automatically improve root-cause localisation.

These results should be interpreted as exploratory findings, not proof of generalisation or causal effectiveness. Further incident-grouped validation and independent held-out testing are needed.

### Trace Analysis

The trace investigation pipeline includes:

- Approximately 391,997 distributed trace spans.
- 7 services.
- 25 operations.
- Operation-normalised trace analysis.
- Parent-child and temporal evidence exploration.

## How It Was Built

FAULTLINE AI was developed using Python and an interactive Streamlit dashboard.

The analytical workflow processes telemetry artifacts, performs data analysis, explores anomaly patterns, investigates service relationships and evaluates root-cause ranking outcomes.

### Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- PyArrow
- RE2-OB Benchmark Dataset
- GitHub
- Streamlit Community Cloud

## Project Architecture

```text
FAULTLINE-AI/
│
├── app.py
├── requirements.txt
│
└── FAULTLINE_DATA/
    └── processed/
        ├── Metrics Artifacts
        ├── Log Artifacts
        ├── Trace Artifacts
        ├── Incident Benchmark Results
        └── Research Outputs
```

*The exact artifact filenames and subdirectories depend on the processed dataset version.*

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/meenalsingh5925-creator/FAULTLINE-AI.git
```

### 2. Navigate to the project directory

```bash
cd FAULTLINE-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Challenges

Key development challenges included processing large telemetry datasets, aligning service identifiers across different data sources, analysing distributed trace relationships, distinguishing anomalies from causal evidence and evaluating ranking performance against benchmark ground truth.

An important research finding was that additional telemetry channels did not necessarily produce better localisation results.

## What We Learned

This project strengthened our understanding of distributed systems, telemetry engineering, anomaly detection, trace analysis, data processing, research evaluation and interactive application development.

We learned that detecting unusual behaviour and identifying the actual root cause are two different problems.

## Future Scope

Planned research and development directions include:

- Incident-grouped validation and independent held-out testing.
- Improved multi-source telemetry fusion.
- More detailed incident-level evidence integration.
- Explainable root-cause ranking.
- Retrieval-grounded AI assistance for investigations.
- Expanded benchmark evaluation across fault scenarios.

Our long-term vision is to develop FAULTLINE AI into an explainable, evidence-driven reliability investigation assistant.

## Limitations

FAULTLINE AI is currently a research-oriented analytical prototype. Its rankings are prioritisation signals rather than verified causal conclusions. It does not currently claim production-grade autonomous remediation or fully autonomous incident resolution.

## Live Application

Explore the deployed application:

**[Launch FAULTLINE AI](https://faultline-ai-lq6l8dgoqnseig5q5wzdmb.streamlit.app/)**

## Acknowledgements

This project uses the RE2-OB benchmark and associated research artifacts for software reliability and root-cause localisation experimentation. Dataset and external resource credits should be maintained according to their original licences and attribution requirements.

---

**FAULTLINE AI — Understand failures. Trace the evidence.**
