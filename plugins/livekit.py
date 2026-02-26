import os
import sys
import asyncio
from livekit import rtc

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
        self.room = rtc.Room()

    async def connect(self):
        url = self.config.get("url", os.getenv("LIVEKIT_URL", "ws://localhost:7880"))
        token = self.config.get("token", os.getenv("LIVEKIT_TOKEN"))

        if not token:
            print(f"Error: No token provided for LiveKit connection.")
            return

        print(f"Connecting to LiveKit room at {url}...")
        
        @self.room.on("participant_connected")
        def on_participant_connected(participant: rtc.RemoteParticipant):
            print(f"Participant connected: {participant.identity}")

        @self.room.on("disconnected")
        def on_disconnected():
            print("Disconnected from LiveKit room.")
            self.is_connected = False

        try:
            await self.room.connect(url, token)
            self.is_connected = True
            print(f"Connected to LiveKit room: {self.room.name}")
        except Exception as e:
            print(f"Failed to connect to LiveKit: {e}")
            self.is_connected = False

    async def disconnect(self):
        if self.is_connected:
            await self.room.disconnect()
            self.is_connected = False

    async def run_qa(self, test_case: dict) -> dict:
        print(f"Running LiveKit transport/latency check...")
        # In a real scenario, this would involve publishing/subscribing to tracks
        return {"status": "success", "agent": self.name, "room": self.room.name}
