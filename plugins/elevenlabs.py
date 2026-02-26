import os
import sys

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class ElevenLabsAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="ElevenLabs",
            description="AI voice synthesis, text-to-speech, and voice cloning platform.",
            config=config
        )

    def connect(self):
        print(f"Initializing ElevenLabs TTS engine...")
        # ElevenLabs specific connection logic
        self.is_connected = True
        print(f"Connected to ElevenLabs API.")

    def run_qa(self, test_case: dict) -> dict:
        print(f"Running ElevenLabs voice quality check...")
        return {"status": "success", "agent": self.name}
