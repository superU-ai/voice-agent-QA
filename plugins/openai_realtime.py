import os
import sys

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class OpenAIRealtimeAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="OpenAI Realtime",
            description="OpenAI Realtime API for voice-to-voice conversational AI.",
            config=config
        )

    def connect(self):
        print(f"Connecting to OpenAI Realtime WebSocket...")
        # OpenAI specific connection logic
        self.is_connected = True
        print(f"Connected to OpenAI Realtime API.")

    def run_qa(self, test_case: dict) -> dict:
        print(f"Running OpenAI Realtime conversational check...")
        return {"status": "success", "agent": self.name}
