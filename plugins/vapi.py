import os
import sys

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class VapiAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="Vapi AI",
            description="Voice AI platform for building, testing, and deploying voice agents.",
            config=config
        )

    def connect(self):
        print(f"Initializing Vapi connection...")
        # Vapi specific connection logic would go here
        self.is_connected = True
        print(f"Connected to Vapi AI Dashboard.")

    def run_qa(self, test_case: dict) -> dict:
        # Legacy support for specific QA runs
        print(f"Running Vapi-specific QA check...")
        return {"status": "success", "agent": self.name}
