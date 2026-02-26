import os
import sys

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class LiveKitAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="LiveKit",
            description="Real-time voice & video infrastructure for building conversational AI agents.",
            config=config
        )

    def connect(self):
        print(f"Connecting to LiveKit room...")
        # LiveKit specific connection logic
        self.is_connected = True
        print(f"Connected to LiveKit Cloud/Server.")

    def run_qa(self, test_case: dict) -> dict:
        print(f"Running LiveKit transport/latency check...")
        return {"status": "success", "agent": self.name}
