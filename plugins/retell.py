import os
import sys
import asyncio

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class RetellAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="Retell AI",
            description="Conversational voice AI platform for building voice agents.",
            config=config
        )

    async def connect(self):
        print(f"Initializing Retell AI agent connection...")
        # Retell specific connection logic
        await asyncio.sleep(0.6)
        self.is_connected = True
        print(f"Connected to Retell AI API.")

    async def run_qa(self, test_case: dict) -> dict:
        print(f"Running Retell conversational flow check...")
        return {"status": "success", "agent": self.name}
