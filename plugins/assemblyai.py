import os
import sys
import asyncio

# Ensure parent directory is in path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Voice_Agent import VoiceAgent

class AssemblyAIAgent(VoiceAgent):
    def __init__(self, config: dict | None = None):
        super().__init__(
            name="AssemblyAI",
            description="AI speech-to-text with real-time transcription and audio intelligence.",
            config=config
        )

    async def connect(self):
        print(f"Connecting to AssemblyAI real-time stream...")
        # AssemblyAI specific connection logic
        await asyncio.sleep(0.5)  # Simulate network latency
        self.is_connected = True
        print(f"Connected to AssemblyAI API.")

    async def run_qa(self, test_case: dict) -> dict:
        print(f"Running AssemblyAI ASR/Analytic check...")
        return {"status": "success", "agent": self.name}
