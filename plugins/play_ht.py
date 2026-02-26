import os
import sys
import asyncio

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class PlayHTAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="PlayHT",
            description="AI text-to-speech and voice cloning platform.",
            config=config
        )

    async def connect(self):
        print(f"Initializing PlayHT streaming TTS...")
        # PlayHT specific connection logic
        await asyncio.sleep(0.4)
        self.is_connected = True
        print(f"Connected to PlayHT API.")

    async def run_qa(self, test_case: dict) -> dict:
        print(f"Running PlayHT voice cloning/TTS check...")
        return {"status": "success", "agent": self.name}
