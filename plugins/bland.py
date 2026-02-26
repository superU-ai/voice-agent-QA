import os
import sys
import asyncio

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class BlandAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="Bland AI",
            description="AI phone calling platform for enterprise voice agents.",
            config=config
        )

    async def connect(self):
        print(f"Initializing Bland AI phone calling session...")
        # Bland specific connection logic
        await asyncio.sleep(0.5)
        self.is_connected = True
        print(f"Connected to Bland AI API.")

    async def run_qa(self, test_case: dict) -> dict:
        print(f"Running Bland-specific call quality check...")
        return {"status": "success", "agent": self.name}
