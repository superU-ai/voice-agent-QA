"""
OpenAI Realtime Plugin
https://platform.openai.com
OpenAI Realtime API for voice-to-voice conversational AI.
"""


class OpenAIRealtimePlugin:
    name = "openai_realtime"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
