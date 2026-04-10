# PurpleMerit Launch War Room Simulation

This assignment simulates a cross-functional launch war room that evaluates a mock product rollout and produces a structured launch decision.

## What is included

- `app.py` — Streamlit UI for a polished, professional dashboard and decision summary
- `src/agents.py` — Product, Data, Marketing/Comms, and Risk/Critic agents
- `src/orchestrator.py` — Coordinator managing agent workflow and final output
- `src/tools.py` — Tool functions for metric aggregation, anomaly detection, sentiment summary, and trend analysis
- `data/mock_dashboard.json` — Mock launch dashboard metrics and user feedback
- `data/release_notes.md` — Feature release notes and known issues
- `run.py` — CLI runner for JSON/YAML output

## Run the app

1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

2. Start the UI

```bash
streamlit run app.py
```

## Output

The system produces a structured final decision with:
- Decision: Proceed / Pause / Roll Back
- Rationale with metric references and feedback summary
- Risk register and mitigations
- 24–48 hour action plan with owners
- Communication plan
- Confidence score and next evidence needs

Logs and trace events are exposed in the UI for complete traceability.
