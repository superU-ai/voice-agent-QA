"""
Deepgram Plugin
https://deepgram.com
AI speech-to-text, text-to-speech, and voice intelligence platform.
"""


class DeepgramPlugin:
    name = "deepgram"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
