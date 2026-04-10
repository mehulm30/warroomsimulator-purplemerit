import json
from src.orchestrator import LaunchWarRoomOrchestrator

if __name__ == '__main__':
    orchestrator = LaunchWarRoomOrchestrator('data/mock_dashboard.json', 'data/release_notes.md')
    output = orchestrator.run()
    print('=== Structured JSON Output ===')
    print(json.dumps(output, indent=2))
    print('\n=== Structured YAML Output ===')
    print(orchestrator.to_yaml(output))
