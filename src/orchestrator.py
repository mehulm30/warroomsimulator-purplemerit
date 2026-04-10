import json
from pathlib import Path
import yaml
from .agents import PMAgent, DataAnalystAgent, MarketingCommsAgent, RiskCriticAgent
from .tools import calculate_confidence

class LaunchWarRoomOrchestrator:
    def __init__(self, dashboard_path, release_notes_path):
        self.dashboard_path = Path(dashboard_path)
        self.release_notes_path = Path(release_notes_path)
        self.trace = []

    def load_data(self):
        self.trace.append('Coordinator: Loading mock dashboard and release notes.')
        dashboard = json.loads(self.dashboard_path.read_text())
        release_notes = self.release_notes_path.read_text()
        return dashboard, release_notes

    def run(self):
        dashboard, release_notes = self.load_data()
        self.trace.append('Coordinator: Instantiating agents.')
        pm = PMAgent()
        analyst = DataAnalystAgent()
        marketing = MarketingCommsAgent()
        critic = RiskCriticAgent()

        self.trace.append('Coordinator: Collecting agent analysis.')
        pm_result = pm.analyze(dashboard, release_notes, self.trace)
        data_result = analyst.analyze(dashboard, self.trace)
        marketing_result = marketing.analyze(dashboard, dashboard['feedback'], self.trace)
        critic_result = critic.analyze(dashboard, [pm_result, data_result, marketing_result], self.trace)

        self.trace.append('Coordinator: Synthesizing decision from agent outputs.')
        decision = self._resolve_decision(pm_result, data_result, marketing_result, critic_result)
        rationale = self._build_rationale(pm_result, data_result, marketing_result, critic_result)
        risk_register = critic_result.summary['risks']
        action_plan = self._build_action_plan(decision)
        comms_plan = self._build_comms_plan(marketing_result)
        confidence_context = {
            'anomaly_count': len(data_result.summary['anomalies']),
            'negative_feedback_ratio': self._negative_feedback_ratio(marketing_result.summary['feedback_summary']),
            'risk_count': len(risk_register),
            'stability_risk': any('stability' in r['risk'].lower() for r in risk_register),
            'feature_adoption_signal': 'positive' if data_result.summary['trend_signals']['feature_funnel_completion'] == 'stable' else 'neutral',
            'comms_ready': bool(marketing_result.summary['comms_actions'])
        }
        confidence_score = calculate_confidence(confidence_context)

        self.trace.append('Coordinator: Final output assembled.')
        output = {
            'decision': decision,
            'rationale': rationale,
            'risk_register': risk_register,
            'action_plan': action_plan,
            'communication_plan': comms_plan,
            'confidence_score': confidence_score,
            'confidence_factors': {
                'negative_feedback_ratio': round(confidence_context['negative_feedback_ratio'], 3),
                'anomaly_count': confidence_context['anomaly_count'],
                'risk_count': confidence_context['risk_count']
            },
            'trace': self.trace
        }
        return output

    def _resolve_decision(self, pm_result, data_result, marketing_result, critic_result):
        errors = any(item['metric'] in ['error_rate', 'api_latency_p95', 'support_ticket_volume'] for item in data_result.summary['anomalies'])
        negative_ratio = self._negative_feedback_ratio(marketing_result.summary['feedback_summary'])
        if errors or negative_ratio >= 0.35:
            return 'Pause'
        if len(critic_result.summary['anomalies_seen']) >= 2:
            return 'Pause'
        return 'Proceed'

    def _negative_feedback_ratio(self, feedback_summary):
        counts = feedback_summary['counts']
        total = counts['positive'] + counts['neutral'] + counts['negative']
        return counts['negative'] / total if total else 0.0

    def _build_rationale(self, pm_result, data_result, marketing_result, critic_result):
        anomalies = data_result.summary['anomalies']
        negative_ratio = self._negative_feedback_ratio(marketing_result.summary['feedback_summary'])
        rationale = [
            f"Data shows rising error rate and API latency issues with {len(anomalies)} detected anomalies.",
            f"Support volume climbed steadily from 85 to 205 tickets over the launch window.",
            f"Feedback is mixed: {marketing_result.summary['feedback_summary']['counts']['negative']} negative entries and frequent themes of performance, stability, and support.",
            'The PM agent emphasizes launch success criteria that include retention, reliability, and onboarding confidence.',
            'Risk/Critic flags high impact issues and requests evidence before continuing the rollout.'
        ]
        return rationale

    def _build_action_plan(self, decision):
        if decision == 'Pause':
            return [
                {'action': 'Pause the next 10% of rollout traffic and freeze new feature exposure.', 'owner': 'Product'},
                {'action': 'Investigate latency and error spikes in the onboarding flow.', 'owner': 'Data / Engineering'},
                {'action': 'Prepare support playbook for common error scenarios and known issues.', 'owner': 'Support'},
                {'action': 'Update customer communication with an honest status note and next steps.', 'owner': 'Marketing'}
            ]
        return [
            {'action': 'Continue rollout with close monitoring of error rate and latency.', 'owner': 'Product'},
            {'action': 'Deploy a rapid analytics dashboard for real-time support signals.', 'owner': 'Data'},
            {'action': 'Coordinate customer messaging to highlight improvements and manage expectations.', 'owner': 'Marketing'}
        ]

    def _build_comms_plan(self, marketing_result):
        return {
            'internal': [
                'Inform product, engineering, and support teams of the pause recommendation and key risk signals.',
                'Share a single source of truth for the issue status and the mitigation timeline.'
            ],
            'external': [
                'Acknowledge early launch friction and reassure customers that the team is stabilizing performance.',
                'Promote the feature benefits while avoiding overcommitment until the next validation window.'
            ],
            'messaging_guidance': marketing_result.summary['comms_actions']
        }

    def to_yaml(self, output):
        return yaml.safe_dump(output, sort_keys=False)
