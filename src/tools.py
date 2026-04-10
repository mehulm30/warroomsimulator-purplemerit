import statistics
from collections import Counter

def aggregate_metrics(metrics):
    summary = {}
    for metric, values in metrics.items():
        if metric == 'dates':
            continue
        summary[metric] = {
            'latest': values[-1],
            'previous': values[-2] if len(values) > 1 else values[-1],
            'trend': values[-3:],
            'mean': round(statistics.mean(values), 4),
            'min': min(values),
            'max': max(values)
        }
    return summary


def detect_anomalies(metrics, sensitivity=1.8):
    anomalies = []
    for metric, values in metrics.items():
        if metric == 'dates':
            continue
        if len(values) < 7:
            continue
        baseline = statistics.mean(values[:-3])
        last_value = values[-1]
        if baseline == 0:
            continue
        ratio = abs(last_value - baseline) / baseline
        if ratio >= 0.1 or abs(last_value - baseline) >= sensitivity:
            anomalies.append({
                'metric': metric,
                'baseline': round(baseline, 4),
                'latest': last_value,
                'change_ratio': round(ratio, 4)
            })
    return anomalies


def compare_trend(metric_values, horizon=3):
    if len(metric_values) < horizon * 2:
        return 'insufficient data'
    recent = sum(metric_values[-horizon:]) / horizon
    prior = sum(metric_values[-horizon * 2:-horizon]) / horizon
    if prior == 0:
        return 'not comparable'
    change = (recent - prior) / prior
    if change >= 0.05:
        return 'improving'
    if change <= -0.05:
        return 'declining'
    return 'stable'


def summarize_feedback(feedback_entries):
    sentiment_counts = {'positive': 0, 'neutral': 0, 'negative': 0}
    themes = Counter()
    for entry in feedback_entries:
        text = entry.lower()
        if any(word in text for word in ['love', 'great', 'helpful', 'fast', 'nice', 'useful', 'polished', 'happy']):
            sentiment_counts['positive'] += 1
        elif any(word in text for word in ['error', 'crash', 'frustrating', 'slow', 'issue', 'unclear', 'blocked', 'delay', 'problem', 'not sure']):
            sentiment_counts['negative'] += 1
        else:
            sentiment_counts['neutral'] += 1

        if 'latency' in text or 'slow' in text or 'delay' in text:
            themes['performance'] += 1
        if 'error' in text or 'crash' in text or 'timeout' in text:
            themes['stability'] += 1
        if 'support' in text or 'docs' in text or 'help' in text:
            themes['support'] += 1
        if 'confusing' in text or 'unclear' in text or 'not sure' in text:
            themes['usability'] += 1
        if 'mobile' in text or 'tablet' in text:
            themes['mobile'] += 1
        if 'marketing' in text or 'messages' in text or 'notice' in text:
            themes['messaging'] += 1
        if 'feature' in text or 'onboarding' in text or 'setup' in text:
            themes['adoption'] += 1
    top_themes = [theme for theme, _ in themes.most_common(4)]
    return {
        'counts': sentiment_counts,
        'top_themes': top_themes,
        'sample_summary': {
            'positive': [entry for entry in feedback_entries if any(word in entry.lower() for word in ['love', 'great', 'helpful', 'fast', 'nice', 'useful', 'polished', 'happy'])][:3],
            'negative': [entry for entry in feedback_entries if any(word in entry.lower() for word in ['error', 'crash', 'frustrating', 'slow', 'issue', 'unclear', 'blocked', 'delay', 'problem', 'not sure'])][:3]
        }
    }


def calculate_confidence(decision_context):
    score = 0
    if decision_context.get('anomaly_count', 0) >= 3:
        score -= 20
    if decision_context.get('negative_feedback_ratio', 0) >= 0.4:
        score -= 20
    if decision_context.get('risk_count', 0) >= 3:
        score -= 15
    if decision_context.get('stability_risk'):
        score -= 15
    if decision_context.get('feature_adoption_signal') == 'positive':
        score += 10
    if decision_context.get('comms_ready'):
        score += 5
    return max(10, min(90, 70 + score))
