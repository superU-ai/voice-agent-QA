import os
import sys

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class HumeAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="Hume AI",
            description="Empathic voice AI with emotion understanding.",
            config=config
        )

    def connect(self):
        print(f"Connecting to Hume EVI (Empathic Voice Interface)...")
        # Hume specific connection logic
        self.is_connected = True
        print(f"Connected to Hume AI API.")

    def run_qa(self, test_case: dict) -> dict:
        print(f"Running Hume empathy/sentiment check...")
        return {"status": "success", "agent": self.name}
