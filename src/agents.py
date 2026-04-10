from dataclasses import dataclass
from . import tools

@dataclass
class AgentResult:
    name: str
    summary: dict
    notes: list

class Agent:
    def __init__(self, name):
        self.name = name

    def annotate(self, message, trace):
        trace.append(f"[{self.name}] {message}")

class PMAgent(Agent):
    def __init__(self):
        super().__init__('Product Manager')

    def analyze(self, dashboard, release_notes, trace):
        self.annotate('Reviewing release notes and defining success criteria.', trace)
        future_impact = 'feature adoption and retention' if 'onboarding' in release_notes.lower() else 'user experience'
        product_goals = {
            'activation_rate_threshold': 0.08,
            'retention_d1_threshold': 0.40,
            'retention_d7_threshold': 0.28,
            'error_rate_threshold': 0.03,
            'api_latency_p95_threshold': 500
        }
        self.annotate('Success criteria set with emphasis on adoption, reliability, and onboarding clarity.', trace)
        return AgentResult(
            name=self.name,
            summary={
                'goals': product_goals,
                'user_impact': 'High for first-time flow and campaign activation',
                'framing': 'We need to determine whether current quality is sufficient for continued rollout or whether stabilization is more important than pace.'
            },
            notes=[
                'Prioritize user trust and onboarding completion.',
                'Known issues on mobile documentation and latency increase launch risk.'
            ]
        )

class DataAnalystAgent(Agent):
    def __init__(self):
        super().__init__('Data Analyst')

    def analyze(self, dashboard, trace):
        self.annotate('Aggregating metrics and computing trends.', trace)
        metrics = dashboard['metrics']
        summary = tools.aggregate_metrics(metrics)
        anomalies = tools.detect_anomalies(metrics)
        trend_signals = {
            'activation_rate': tools.compare_trend(metrics['activation_rate']),
            'dau': tools.compare_trend(metrics['dau']),
            'retention_d1': tools.compare_trend(metrics['retention_d1']),
            'retention_d7': tools.compare_trend(metrics['retention_d7']),
            'error_rate': tools.compare_trend(metrics['error_rate']),
            'api_latency_p95': tools.compare_trend(metrics['api_latency_p95']),
            'support_ticket_volume': tools.compare_trend(metrics['support_ticket_volume']),
            'feature_funnel_completion': tools.compare_trend(metrics['feature_funnel_completion']),
            'payment_success_rate': tools.compare_trend(metrics['payment_success_rate']),
            'churn_rate': tools.compare_trend(metrics['churn_rate'])
        }
        self.annotate('Detected anomalies and trend direction for key metrics.', trace)
        return AgentResult(
            name=self.name,
            summary={
                'metric_summary': summary,
                'anomalies': anomalies,
                'trend_signals': trend_signals,
                'confidence': 'moderate',
                'notes': [
                    'Error rate, latency, and support volume are deteriorating through the launch window.',
                    'Adoption funnel and retention show early signs of stress after initial launch.']
            },
            notes=[]
        )

class MarketingCommsAgent(Agent):
    def __init__(self):
        super().__init__('Marketing / Comms')

    def analyze(self, dashboard, feedback, trace):
        self.annotate('Evaluating customer perception and current messaging posture.', trace)
        feedback_summary = tools.summarize_feedback(feedback)
        top_themes = feedback_summary['top_themes']
        comms_actions = [
            'Align launch communication to be transparent about performance fixes.',
            'Emphasize the positive value of the onboarding workflow while acknowledging early issues.',
            'Coordinate with support to set expectations for customers experiencing delays.'
        ]
        self.annotate('Generated communication guidance based on sentiment and recurring themes.', trace)
        return AgentResult(
            name=self.name,
            summary={
                'feedback_summary': feedback_summary,
                'top_themes': top_themes,
                'comms_actions': comms_actions,
                'customer_perception': 'mixed but salvageable with honest messaging'
            },
            notes=[]
        )

class RiskCriticAgent(Agent):
    def __init__(self):
        super().__init__('Risk / Critic')

    def analyze(self, dashboard, agent_summaries, trace):
        self.annotate('Challenging assumptions and requesting evidence.', trace)
        metrics = dashboard['metrics']
        anomalies = tools.detect_anomalies(metrics, sensitivity=1.2)
        risks = [
            {'risk': 'Performance degradation', 'impact': 'High', 'mitigation': 'Pause rollout and stabilize API latency.'},
            {'risk': 'User trust erosion', 'impact': 'High', 'mitigation': 'Issue honest status update and support playbook.'},
            {'risk': 'Support overload', 'impact': 'Medium', 'mitigation': 'Pre-brief support with triage guidance for errors and delays.'}
        ]
        evidence_requests = [
            'Confirm whether latency anomalies are isolated to new onboarding paths or platform-wide.',
            'Validate whether error rate spikes correlate with the new feature cohort only.',
            'Check if support ticket volume rise is due to feature adoption or unrelated churn signals.'
        ]
        self.annotate('Compiled risk register items and evidence requests.', trace)
        return AgentResult(
            name=self.name,
            summary={
                'risks': risks,
                'evidence_requests': evidence_requests,
                'anomalies_seen': anomalies,
                'critical_questions': [
                    'Do we have enough confidence in current stability to continue?',
                    'Are support and product ready to contain the next 24-hour window?'
                ]
            },
            notes=[]
        )
