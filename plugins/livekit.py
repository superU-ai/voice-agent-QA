"""
LiveKit Plugin
https://livekit.io
Real-time voice & video infrastructure for building conversational AI agents.
"""


class LiveKitPlugin:
    name = "livekit"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
