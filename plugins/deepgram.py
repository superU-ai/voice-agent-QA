import os
import sys
import asyncio

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class DeepgramAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="Deepgram",
            description="AI speech-to-text, text-to-speech, and voice intelligence platform.",
            config=config
        )

    async def connect(self):
        print(f"Connecting to Deepgram WebSocket...")
        # Deepgram specific connection logic
        await asyncio.sleep(0.4)
        self.is_connected = True
        print(f"Connected to Deepgram API.")

    async def run_qa(self, test_case: dict) -> dict:
        print(f"Running Deepgram ASR/TTS check...")
        return {"status": "success", "agent": self.name}
