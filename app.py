import streamlit as st
import json
import pandas as pd
from src.orchestrator import LaunchWarRoomOrchestrator

st.set_page_config(page_title='PurpleMerit Launch War Room', layout='centered')

st.title('War Room Simulator')
st.markdown('A multi-agent decision system for evaluating rollout quality, risk, and next steps.')

orchestrator = LaunchWarRoomOrchestrator('data/mock_dashboard.json', 'data/release_notes.md')
output = orchestrator.run()

with st.expander('Launch Decision'): 
    st.metric('Decision', output['decision'])
    st.metric('Confidence score', output['confidence_score'])
    st.write('### Rationale')
    for item in output['rationale']:
        st.write(f'- {item}')

col1, col2 = st.columns(2)
with col1:
    st.subheader('Final Action Plan')
    for step in output['action_plan']:
        st.write(f"**{step['owner']}**: {step['action']}")

with col2:
    st.subheader('Communication Plan')
    st.write('**Internal**')
    for item in output['communication_plan']['internal']:
        st.write(f'- {item}')
    st.write('**External**')
    for item in output['communication_plan']['external']:
        st.write(f'- {item}')

st.markdown('---')

st.subheader('Dashboard Metrics')
with open('data/mock_dashboard.json', 'r', encoding='utf-8') as f:
    dashboard = json.load(f)
metrics = dashboard['metrics']
df = pd.DataFrame(metrics)
metric_groups = [
    ('Activation & Retention', ['activation_rate', 'retention_d1', 'retention_d7', 'feature_funnel_completion']),
    ('Stability Signals', ['error_rate', 'api_latency_p95', 'payment_success_rate']),
    ('Adoption & Support', ['dau', 'support_ticket_volume', 'churn_rate'])
]
for title, keys in metric_groups:
    st.write(f'### {title}')
    st.line_chart(df[['dates'] + keys].set_index('dates'))

st.markdown('---')

st.subheader('Release Notes & Known Issues')
with open('data/release_notes.md', 'r', encoding='utf-8') as file:
    st.markdown(file.read())

st.markdown('---')

st.subheader('Agent Trace Log')
for entry in output['trace']:
    st.write(f'- {entry}')

st.markdown('---')

st.subheader('Structured Final Output (JSON)')
st.json(output)
